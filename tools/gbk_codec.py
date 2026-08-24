#!/usr/bin/env python3
"""
GBK/WINDOWS-1252 编解码工具。

API:
    decode_1252_file(path) -> list[str]    # 每行保留 CRLF 标记
    encode_gbk_text(text) -> bytes
    validate_gbk_bytes(b) -> (ok, msg)
    count_crlf(b) -> int
    count_markers(text, marker) -> int
"""
import os
import sys


def decode_1252_file(path):
    """读取 WINDOWS-1252 编码文件,返回行列表(保留 \\r\\n)。"""
    with open(path, 'rb') as f:
        raw = f.read()
    return raw.decode('windows-1252').splitlines(keepends=True)


def decode_1252_bytes(raw: bytes):
    """WINDOWS-1252 解码字节。"""
    return raw.decode('windows-1252')


def encode_gbk_text(text: str) -> bytes:
    """文本 → GBK 字节。失败抛 UnicodeEncodeError。"""
    return text.encode('gbk')


def validate_gbk_bytes(b: bytes) -> tuple:
    """验证字节是合法 GBK。"""
    try:
        b.decode('gbk')
        return (True, 'OK')
    except UnicodeDecodeError as e:
        return (False, f'GBK decode failed at byte {e.start}: {e.reason}')


def count_crlf(b: bytes) -> int:
    """统计 \\r\\n 数量。"""
    return b.count(b'\r\n')


def count_lf_only(b: bytes) -> int:
    """统计单独的 \\n 数量(应为 0,若有则为编码异常)。"""
    count = 0
    for i, byte in enumerate(b):
        if byte == 0x0A:
            if i == 0 or b[i-1] != 0x0D:
                count += 1
    return count


def count_markers(text: str, marker: str) -> int:
    """统计文本中 marker 出现次数(整行匹配)。"""
    return sum(1 for line in text.splitlines() if line.lstrip().startswith(marker))


def normalize_line_endings(lines: list, target: str = 'crlf') -> list:
    """统一行终止符。target: 'crlf'|'lf'|'cr'。"""
    out = []
    for line in lines:
        # 移除所有已有行终止符
        stripped = line.rstrip('\r\n')
        if target == 'crlf':
            out.append(stripped + '\r\n')
        elif target == 'lf':
            out.append(stripped + '\n')
        elif target == 'cr':
            out.append(stripped + '\r')
        else:
            raise ValueError(f'Unknown target: {target}')
    return out


def safe_write_gbk(path: str, content: str):
    """以 GBK 编码写文件,带校验。"""
    b = encode_gbk_text(content)
    ok, msg = validate_gbk_bytes(b)
    if not ok:
        raise RuntimeError(f'GBK validation failed: {msg}')
    with open(path, 'wb') as f:
        f.write(b)


if __name__ == '__main__':
    # CLI 模式:校验文件
    if len(sys.argv) < 2:
        print('Usage: gbk_codec.py <file> [--crlf-only]')
        sys.exit(1)
    path = sys.argv[1]
    if not os.path.exists(path):
        print(f'File not found: {path}')
        sys.exit(1)
    with open(path, 'rb') as f:
        b = f.read()
    ok, msg = validate_gbk_bytes(b)
    crlf = count_crlf(b)
    lf_only = count_lf_only(b)
    print(f'Path: {path}')
    print(f'GBK decode: {"OK" if ok else "FAIL " + msg}')
    print(f'Size: {len(b)} bytes')
    print(f'CRLF count: {crlf}')
    print(f'Lone LF count: {lf_only}')
    sys.exit(0 if ok else 1)