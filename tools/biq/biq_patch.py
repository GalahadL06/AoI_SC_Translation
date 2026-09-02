"""BIQ extractor/rebuilder.

基于 ConquestsEditor1.51 decompiled source (IO.java) 的字段定义,
精确提取和重建 BIQ 文件的 user-facing 字符串字段.

策略:
  - extract: 按 fileDataLength 遍历 records, 对每个 record 按 SECTION_SPECS 解析字段
  - rebuild: 读取 EN BIQ 二进制 + translations JSON, 把翻译字段写回对应偏移,
              其他字节从 EN BIQ 复制 (byte-level 保留不变)

JSON 数据约定 (供翻译时使用):
  - string 字段 (name, leaderName, etc): str (Unicode, UTF-8 in JSON)
  - int 字段 (numCities, numMilitaryLeaders, etc): int
  - raw 字节字段 (_ints_vanilla, allowedResources, etc): base64 str

用法:
  python3 biq_patch.py extract <input.biq> <output.json>
  python3 biq_patch.py rebuild <input.biq> <translations.json> <output.biq>
  python3 biq_patch.py validate <biq1.biq> <biq2.biq>
"""

import base64
import json
import struct
import sys
from pathlib import Path

from biq_specs import SECTION_SPECS, SECTION_ORDER, NON_TRANSLATABLE_SECTIONS, SKIP_SECTIONS


# -----------------------------------------------------------------------------
# Constants
# -----------------------------------------------------------------------------
HEADER_MAGIC = b'BICXVER#'
DESCRIPTION_LEN = 640
TITLE_LEN = 64
SECTION_HEADER_LEN = 8
FILEDATALENGTH_LEN = 4


# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------
def b2s(b):
    """bytes → base64 string (for JSON)."""
    return base64.b64encode(b).decode('ascii')


def s2b(s):
    """base64 string → bytes."""
    return base64.b64decode(s)


def read_int(data, off):
    return struct.unpack('<I', data[off:off+4])[0]


def read_str(data, off, size):
    """Read fixed-width string, strip trailing padding bytes.

    Strips trailing mix of 0x00 (null) and 0xCC (MSVC debug heap pattern),
    common in BIQ files especially mods.

    Tries GBK first (for Chinese BIQ), with errors='ignore' to skip
    invalid GBK sequences (mod authors sometimes mix latin1 with GBK).
    """
    raw = data[off:off+size]
    # Strip trailing 0x00 OR 0xCC (mixed)
    raw = raw.rstrip(b'\x00\xcc')
    # Try GBK first, ignore invalid bytes
    gbk_result = raw.decode('gbk', errors='ignore')
    # If GBK has Chinese chars, use it
    if any('\u4e00' <= c <= '\u9fff' for c in gbk_result):
        return gbk_result
    # Otherwise try cp1252
    cp_result = raw.decode('cp1252', errors='replace')
    return cp_result


def read_bytes(data, off, size):
    return data[off:off+size]


def parse_header(data):
    """Parse BIQ file header.

    Layout (from ConquestsEditor IO.java):
      0x00-0x03: verString (4 bytes "BICX")
      0x04-0x07: extra (4 bytes, often "VER#")
      0x08-0x17: 4 misc ints (16 bytes)
      0x18-0x1B: majorVersion (4 bytes)
      0x1C-0x1F: minorVersion (4 bytes)
      0x20-0x29F: description (640 bytes)
      0x2A0-0x2DF: title (64 bytes)
      0x2E0: first section magic
    """
    if data[:4] != b'BICX' and data[:4] != b'BIC ' and data[:4] != b'BICQ':
        raise ValueError(f"Not a BIQ file: magic={data[:8]!r}")

    ver_string = data[:4].decode('cp1252', errors='replace')
    extra = data[4:8].decode('cp1252', errors='replace')
    misc_ints = list(struct.unpack('<4I', data[8:24]))
    major, minor = struct.unpack('<II', data[24:32])

    desc_off = 32
    description = data[desc_off:desc_off+DESCRIPTION_LEN]
    title_off = desc_off + DESCRIPTION_LEN  # 32 + 640 = 672 = 0x2A0
    title = data[title_off:title_off+TITLE_LEN]
    body_start = title_off + TITLE_LEN  # 672 + 64 = 736 = 0x2E0

    return {
        'verString': ver_string,
        'extra': extra,
        'misc_ints': misc_ints,
        'major': major,
        'minor': minor,
        'description': description,
        'title': title,
        'body_start': body_start,
    }


def find_sections(data, body_start=0):
    """Find all sections in BIQ file body."""
    sections = []
    for sec_name in SECTION_ORDER:
        sb = sec_name.encode('cp1252')
        idx = body_start
        while idx < len(data):
            idx = data.find(sb, idx)
            if idx < 0:
                break
            if idx + SECTION_HEADER_LEN <= len(data):
                num = struct.unpack('<I', data[idx+4:idx+8])[0]
                if 0 < num < 10000:
                    if idx + SECTION_HEADER_LEN + FILEDATALENGTH_LEN <= len(data):
                        dl = struct.unpack('<I', data[idx+8:idx+12])[0]
                        if 0 < dl < 100000:
                            prev = data[max(0, idx-1):idx]
                            if not prev.isalpha():
                                sections.append({
                                    'name': sec_name,
                                    'offset': idx,
                                    'num_records': num,
                                    'records_start': idx + SECTION_HEADER_LEN,
                                })
                                break
            idx += 1
    return sections


def find_num_eras(data, sections):
    """Find numEras from ERAS section."""
    for sec in sections:
        if sec['name'] == 'ERAS':
            return sec['num_records']
    return 4


# -----------------------------------------------------------------------------
# Field parsing - based on SECTION_SPECS
# -----------------------------------------------------------------------------
def parse_field(data, off, spec, parsed_so_far, num_eras):
    """Parse a single field per spec. Returns (value, new_offset, size_consumed).

    Value types in parsed_so_far:
      - int: small ints (count_field values)
      - str: translatable strings
      - bytes: raw bytes (preserved)
    """
    if len(spec) == 3:
        name, size, translatable = spec
        is_array = False
        count_field = None
    else:
        name, size, translatable, is_array, count_field = spec

    if size == 'rest':
        return None, off, None  # handled at record level

    if size == 'var_resource_bytes':
        num_res_raw = parsed_so_far.get('numTotalResources', 0)
        if isinstance(num_res_raw, bytes):
            num_res = struct.unpack('<I', num_res_raw)[0]
        else:
            num_res = num_res_raw
        actual_size = (num_res + 7) // 8
        return data[off:off+actual_size], off + actual_size, actual_size

    if isinstance(size, int):
        actual_size = size
    else:
        raise ValueError(f"Unknown size: {size}")

    if is_array:
        if count_field == '__NUM_ERAS__':
            count_value = num_eras
        else:
            count_value_raw = parsed_so_far.get(count_field, 0)
            if isinstance(count_value_raw, bytes):
                count_value = struct.unpack('<I', count_value_raw)[0]
            elif isinstance(count_value_raw, int):
                count_value = count_value_raw
            else:
                count_value = int(count_value_raw) if count_value_raw else 0
        elem_size = size
        array_total = elem_size * count_value
        if array_total == 0:
            return [], off, 0
        if translatable:
            arr = []
            cur = off
            for _ in range(count_value):
                s = data[cur:cur+elem_size].rstrip(b'\x00').decode('cp1252', errors='replace')
                arr.append(s)
                cur += elem_size
            return arr, cur, array_total
        else:
            return data[off:off+array_total], off + array_total, array_total
    else:
        # Single field
        if translatable and actual_size >= 1:
            # String field (any size, including leaderTitle 24 bytes, pluralName 32 bytes, etc.)
            return read_str(data, off, actual_size), off + actual_size, actual_size
        elif not translatable and actual_size >= 4:
            # int field, store as int (NOT bytes) so count_field references work
            # But we ALSO need raw bytes for rebuild fidelity
            # Store as int; rebuild will use original_data (not parsed value)
            return read_int(data, off), off + actual_size, actual_size
        elif actual_size == 1:
            return data[off], off + 1, 1
        else:
            return data[off:off+actual_size], off + actual_size, actual_size


def parse_record(data, off, num_eras, section_spec):
    """Parse a single record.

    Returns (parsed_fields_dict, next_record_offset).
    parsed_fields dict:
      - int for small ints (also for count_field references)
      - str for translatable strings
      - list[str] for translatable arrays
      - bytes for raw bytes (will be base64'd in JSON)
    """
    file_data_length = read_int(data, off)
    rec_start = off + FILEDATALENGTH_LEN
    rec_end = off + FILEDATALENGTH_LEN + file_data_length

    cur = rec_start
    parsed = {}

    # First pass: collect raw bytes for each segment
    # Second pass: extract int values needed by count_field

    # Find all count_field references in spec (forward references)
    # Parse record in order, storing both raw bytes AND extracted int values

    for spec in section_spec:
        if len(spec) == 3:
            name, size, translatable = spec
            is_array = False
            count_field = None
        else:
            name, size, translatable, is_array, count_field = spec

        if size == 'rest':
            actual_size = rec_end - cur
            parsed['__rest_bytes__'] = data[cur:cur+actual_size]
            cur = rec_end
            continue

        if size == 'var_resource_bytes':
            num_res = parsed.get('numTotalResources', 0)
            if isinstance(num_res, bytes):
                num_res = int.from_bytes(num_res[:4], 'little')
            actual_size = (num_res + 7) // 8
            parsed[name] = data[cur:cur+actual_size]
            cur += actual_size
            continue

        if isinstance(size, int):
            actual_size = size
        else:
            raise ValueError(f"Unknown size: {size}")

        if is_array:
            count_value_raw = parsed.get(count_field, 0) if count_field != '__NUM_ERAS__' else num_eras
            if isinstance(count_value_raw, bytes):
                # Try to extract first 4 bytes as int (LE, signed)
                if len(count_value_raw) >= 4:
                    count_value = int.from_bytes(count_value_raw[:4], 'little', signed=True)
                else:
                    count_value = 0
            elif isinstance(count_value_raw, int):
                count_value = count_value_raw
            else:
                count_value = int(count_value_raw) if count_value_raw else 0
            # Guard: if count_value is huge (likely a misread), clamp to 0
            if count_value < 0 or count_value > 10000:
                count_value = 0
            elem_size = size
            array_total = elem_size * count_value
            if array_total == 0:
                parsed[name] = []
                continue
            if translatable:
                arr = []
                p = cur
                for _ in range(count_value):
                    raw = data[p:p+elem_size]
                    raw = raw.rstrip(b'\x00\xcc')
                    gbk_result = raw.decode('gbk', errors='ignore')
                    if any('\u4e00' <= c <= '\u9fff' for c in gbk_result):
                        s = gbk_result
                    else:
                        s = raw.decode('cp1252', errors='replace')
                    arr.append(s)
                    p += elem_size
                parsed[name] = arr
            else:
                parsed[name] = data[cur:cur+array_total]
            cur += array_total
        else:
            if translatable and actual_size >= 1:
                # String field (any size >= 1, including leaderTitle 24 bytes, pluralName 32 bytes, etc.)
                parsed[name] = read_str(data, cur, actual_size)
                cur += actual_size
            elif actual_size == 1:
                parsed[name] = data[cur]
                cur += 1
            else:
                # int or raw bytes — store as bytes for rebuild fidelity
                parsed[name] = data[cur:cur+actual_size]
                cur += actual_size

    assert cur == rec_end, f"Parse mismatch: cur=0x{cur:x} vs rec_end=0x{rec_end:x} (sec fileDataLength={file_data_length})"

    return parsed, rec_end


# -----------------------------------------------------------------------------
# JSON conversion (bytes ↔ base64)
# -----------------------------------------------------------------------------
def to_json_safe(parsed):
    """Convert parsed dict to JSON-safe form (bytes → base64 str)."""
    result = {}
    for k, v in parsed.items():
        if isinstance(v, bytes):
            result[k] = {'__bytes_b64__': b2s(v)}
        elif isinstance(v, list):
            # Could contain bytes? Translate to list of items
            result[k] = v
        else:
            result[k] = v
    return result


def from_json_safe(parsed):
    """Convert JSON dict back to bytes form for rebuild."""
    result = {}
    for k, v in parsed.items():
        if isinstance(v, dict) and '__bytes_b64__' in v:
            result[k] = s2b(v['__bytes_b64__'])
        else:
            result[k] = v
    return result


# -----------------------------------------------------------------------------
# Extract
# -----------------------------------------------------------------------------
def extract_to_json(input_biq_path, output_json_path):
    """Extract all translatable fields to JSON."""
    with open(input_biq_path, 'rb') as f:
        data = f.read()

    header = parse_header(data)
    sections = find_sections(data, header['body_start'])
    num_eras = find_num_eras(data, sections)

    result = {
        'header': {
            'major': header['major'],
            'minor': header['minor'],
            'description_raw': base64.b64encode(header['description']).decode('ascii'),
            'description': header['description'].rstrip(b'\x00\xcc').decode('cp1252', errors='replace'),
            'title_raw': base64.b64encode(header['title']).decode('ascii'),
            'title': header['title'].rstrip(b'\x00\xcc').decode('cp1252', errors='replace'),
        },
        'sections': {},
    }

    for sec in sections:
        sec_name = sec['name']
        if sec_name in SKIP_SECTIONS:
            continue
        if sec_name not in SECTION_SPECS:
            print(f"WARN: Unknown section {sec_name}, skipping", file=sys.stderr)
            continue

        spec = SECTION_SPECS[sec_name]
        records = {}
        off = sec['records_start']

        for i in range(sec['num_records']):
            try:
                parsed, next_off = parse_record(data, off, num_eras, spec)
                records[i] = to_json_safe(parsed)
                off = next_off
            except Exception as e:
                print(f"ERROR parsing {sec_name}[{i}] @ 0x{off:x}: {e}", file=sys.stderr)
                records[i] = {'_error': str(e), '_offset': off}
                # Try to recover
                try:
                    file_dl = read_int(data, off)
                    if 0 < file_dl < 100000:
                        off += FILEDATALENGTH_LEN + file_dl
                    else:
                        break
                except:
                    break

        result['sections'][sec_name] = {
            'num_records': sec['num_records'],
            'records': records,
        }

    with open(output_json_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=1)

    return result


# -----------------------------------------------------------------------------
# Rebuild
# -----------------------------------------------------------------------------
def encode_field(value, size):
    """Encode a string field back to fixed-width bytes (GBK)."""
    if isinstance(value, bytes):
        s = value.decode('cp1252', errors='replace')
    else:
        s = value
    encoded = s.encode('gbk', errors='replace')
    if len(encoded) > size:
        raise ValueError(f"Field too long ({len(encoded)} > {size}): {s!r}")
    return encoded + b'\x00' * (size - len(encoded))


def encode_array(arr, elem_size):
    """Encode array of strings to fixed-width bytes."""
    result = b''
    for s in arr:
        if isinstance(s, bytes):
            s = s.decode('cp1252', errors='replace')
        encoded = s.encode('gbk', errors='replace')
        if len(encoded) > elem_size:
            raise ValueError(f"Array element too long ({len(encoded)} > {elem_size}): {s!r}")
        result += encoded + b'\x00' * (elem_size - len(encoded))
    return result


def rebuild_record(original_data, off, parsed_values, num_eras, section_spec):
    """Rebuild a single record. Returns new data bytes (NOT including fileDataLength).

    Logic:
      - Copy ALL bytes from original record first
      - Then overwrite translatable string fields with new translations
    """
    file_data_length = read_int(original_data, off)
    orig_end = off + FILEDATALENGTH_LEN + file_data_length

    # Start with copy of original record data
    new_record = bytearray(file_data_length)
    new_record[:] = original_data[off+FILEDATALENGTH_LEN:orig_end]

    cur = 0  # offset within record data
    parsed = parsed_values

    for spec in section_spec:
        if len(spec) == 3:
            name, size, translatable = spec
            is_array = False
            count_field = None
        else:
            name, size, translatable, is_array, count_field = spec

        if size == 'rest':
            cur = file_data_length
            continue

        if size == 'var_resource_bytes':
            num_res_raw = parsed.get('numTotalResources', 0)
            if isinstance(num_res_raw, bytes):
                num_res = struct.unpack('<I', num_res_raw)[0]
            else:
                num_res = num_res_raw
            actual_size = (num_res + 7) // 8
            cur += actual_size
            continue

        if isinstance(size, int):
            actual_size = size
        else:
            raise ValueError(f"Unknown size: {size}")

        if is_array:
            # Resolve count
            if count_field == '__NUM_ERAS__':
                count_value = num_eras
            else:
                count_value_raw = parsed.get(count_field, 0)
                if isinstance(count_value_raw, bytes):
                    count_value = struct.unpack('<I', count_value_raw)[0]
                else:
                    count_value = int(count_value_raw) if count_value_raw else 0
            elem_size = size
            array_total = elem_size * count_value

            if translatable and name in parsed:
                arr = parsed[name]
                if isinstance(arr, list):
                    if len(arr) != count_value:
                        raise ValueError(f"{name}: expected {count_value} elements, got {len(arr)}")
                    new_record[cur:cur+array_total] = encode_array(arr, elem_size)
            # Either way, advance
            cur += array_total
        else:
            if translatable and name in parsed and actual_size >= 1:
                value = parsed[name]
                new_record[cur:cur+actual_size] = encode_field(value, actual_size)
                cur += actual_size
            else:
                # Copy original bytes (int or raw bytes)
                cur += actual_size

    assert cur == file_data_length, f"Rebuild mismatch: cur={cur} vs fileDataLength={file_data_length}"

    return bytes(new_record)


def rebuild_from_json(input_biq_path, translations_path, output_biq_path):
    """Rebuild BIQ file using translations JSON."""
    with open(input_biq_path, 'rb') as f:
        data = bytearray(f.read())

    with open(translations_path, 'r', encoding='utf-8') as f:
        trans = json.load(f)

    header = parse_header(data)
    sections = find_sections(data, header['body_start'])
    num_eras = find_num_eras(data, sections)

    trans_sections = trans.get('sections', {})
    trans_header = trans.get('header', {})

    # Rebuild header description and title if translated
    desc_off = 32  # description starts at offset 0x20 (after verString + extra + 4 misc ints + major + minor)
    title_off = desc_off + DESCRIPTION_LEN  # 32 + 640 = 672 = 0x2A0
    if 'description' in trans_header and trans_header['description']:
        desc_zh = trans_header['description']
        try:
            encoded = desc_zh.encode('gbk', errors='replace')
            if len(encoded) <= DESCRIPTION_LEN:
                data[desc_off:desc_off+DESCRIPTION_LEN] = encoded + b'\x00' * (DESCRIPTION_LEN - len(encoded))
            else:
                print(f"WARN: header description too long ({len(encoded)} > {DESCRIPTION_LEN})", file=sys.stderr)
        except Exception as e:
            print(f"WARN: header description encode failed: {e}", file=sys.stderr)
    if 'title' in trans_header and trans_header['title']:
        title_zh = trans_header['title']
        try:
            encoded = title_zh.encode('gbk', errors='replace')
            if len(encoded) <= TITLE_LEN:
                data[title_off:title_off+TITLE_LEN] = encoded + b'\x00' * (TITLE_LEN - len(encoded))
            else:
                print(f"WARN: header title too long ({len(encoded)} > {TITLE_LEN})", file=sys.stderr)
        except Exception as e:
            print(f"WARN: header title encode failed: {e}", file=sys.stderr)

    for sec in sections:
        sec_name = sec['name']
        if sec_name in SKIP_SECTIONS:
            continue
        if sec_name not in SECTION_SPECS:
            continue
        if sec_name not in trans_sections:
            continue

        spec = SECTION_SPECS[sec_name]
        trans_records = trans_sections[sec_name].get('records', {})

        off = sec['records_start']
        for i in range(sec['num_records']):
            try:
                file_data_length = read_int(data, off)
            except Exception as e:
                print(f"ERROR reading fileDataLength at {sec_name}[{i}] @ 0x{off:x}: {e}", file=sys.stderr)
                break
            orig_end = off + FILEDATALENGTH_LEN + file_data_length

            key = str(i)
            if key not in trans_records and i not in trans_records:
                off = orig_end
                continue

            parsed_raw = trans_records.get(key) or trans_records.get(i)
            parsed = from_json_safe(parsed_raw)

            try:
                new_record_data = rebuild_record(data, off, parsed, num_eras, spec)
            except Exception as e:
                print(f"ERROR rebuilding {sec_name}[{i}] @ 0x{off:x}: {e}", file=sys.stderr)
                off = orig_end
                continue

            # Write back
            data[off+FILEDATALENGTH_LEN:orig_end] = new_record_data
            off = orig_end

    with open(output_biq_path, 'wb') as f:
        f.write(data)


# -----------------------------------------------------------------------------
# Validation
# -----------------------------------------------------------------------------
def validate_biq(biq1_path, biq2_path):
    """Compare two BIQ files at field level."""
    with open(biq1_path, 'rb') as f:
        d1 = f.read()
    with open(biq2_path, 'rb') as f:
        d2 = f.read()

    if len(d1) != len(d2):
        print(f"File sizes differ: {len(d1)} vs {len(d2)}")

    h1 = parse_header(d1)
    h2 = parse_header(d2)
    s1 = find_sections(d1, h1['body_start'])
    s2 = find_sections(d2, h2['body_start'])

    diffs = []
    for sec1, sec2 in zip(s1, s2):
        if sec1['name'] != sec2['name']:
            diffs.append({'error': f'section name: {sec1["name"]} vs {sec2["name"]}'})
            continue

        if sec1['num_records'] != sec2['num_records']:
            diffs.append({'error': f'{sec1["name"]}: record count mismatch'})

        sec_name = sec1['name']
        if sec_name in SKIP_SECTIONS:
            continue
        if sec_name not in SECTION_SPECS:
            continue

        spec = SECTION_SPECS[sec_name]
        off1 = sec1['records_start']
        off2 = sec2['records_start']
        n1 = find_num_eras(d1, s1)
        n2 = find_num_eras(d2, s2)

        for i in range(min(sec1['num_records'], sec2['num_records'])):
            try:
                p1, next1 = parse_record(d1, off1, n1, spec)
                p2, next2 = parse_record(d2, off2, n2, spec)
            except Exception as e:
                diffs.append({'error': f'{sec_name}[{i}]: parse error: {e}'})
                break

            for fname in p1:
                if fname not in p2:
                    continue
                v1 = p1[fname]
                v2 = p2[fname]
                if isinstance(v1, str) and isinstance(v2, str):
                    if v1 != v2:
                        diffs.append({
                            'section': sec_name, 'idx': i, 'field': fname,
                            'a': v1, 'b': v2,
                        })
                elif isinstance(v1, list) and isinstance(v2, list):
                    if len(v1) != len(v2):
                        diffs.append({'section': sec_name, 'idx': i, 'field': fname,
                                      'note': f'array len: {len(v1)} vs {len(v2)}'})
                        continue
                    for j, (e1, e2) in enumerate(zip(v1, v2)):
                        if e1 != e2:
                            diffs.append({'section': sec_name, 'idx': i, 'field': f'{fname}[{j}]',
                                          'a': e1, 'b': e2})

            off1 = next1
            off2 = next2

    return diffs


# -----------------------------------------------------------------------------
# CLI
# -----------------------------------------------------------------------------
def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == 'extract':
        if len(sys.argv) != 4:
            print("Usage: biq_patch.py extract <input.biq> <output.json>", file=sys.stderr)
            sys.exit(1)
        result = extract_to_json(sys.argv[2], sys.argv[3])
        total = 0
        for sec_name, sec_data in result['sections'].items():
            num = len(sec_data['records'])
            total += num
            print(f'  {sec_name:6s}: {num} records')
        print(f'Total records: {total}')

    elif cmd == 'rebuild':
        if len(sys.argv) != 5:
            print("Usage: biq_patch.py rebuild <input.biq> <translations.json> <output.biq>", file=sys.stderr)
            sys.exit(1)
        rebuild_from_json(sys.argv[2], sys.argv[3], sys.argv[4])
        print(f"Wrote {sys.argv[4]}")

    elif cmd == 'validate':
        if len(sys.argv) != 4:
            print("Usage: biq_patch.py validate <biq1.biq> <biq2.biq>", file=sys.stderr)
            sys.exit(1)
        diffs = validate_biq(sys.argv[2], sys.argv[3])
        print(f"Field-level differences: {len(diffs)}")
        for d in diffs[:30]:
            print(f'  {d}')
        if len(diffs) > 30:
            print(f'  ... and {len(diffs) - 30} more')

    else:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()