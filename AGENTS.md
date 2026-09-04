# 文明3 Mod 汉化项目 — AGENTS.md

> 权威规则文档。所有翻译作业**必须**遵循本文档。
> 上下文过长或手感丢失时,**第一时间重读本文档**。
> 任何规则变更必须更新本文档并 commit `docs: amend AGENTS.md`。

---

## 0. 项目总览

| 项 | 路径 |
|---|---|
| 源 mod(只读) | `/home/galahadl/文件/Civ3Mods/<MOD>/` |
| 参考汉化(只读) | `/home/galahadl/文件/Civ3Mods/文明3汉化补丁/` |
| 翻译产物 | `/home/galahadl/文件/Civ3Mods/Translated/<MOD>/`(git 仓库) |
| 历史参考 | `/home/galahadl/文件/Civ3Mods/仅供参考.md` |
| BIQ 工具 | `/home/galahadl/文件/Civ3Mods/ConquestsEditor1.51/` |

### 目标 mod 清单

| Mod | 源路径 | 备注 |
|---|---|---|
| AOI | `AOI/AoI` + `AOI/*.biq` | 殖民主义题材,3 个 biq |
| CCM3 | `CCM3/CCM3` | 扩展百科,75K 行 Civilopedia |
| HOF V4 | `CCM3/HOF/HOF_V4.00` | 仅 4 个 biq 变体 |
| RARR 1.8 | `CCM3/RARR` | 3 个 biq |
| WW2-Global Gold | `CCM3/WW2-Global Gold/...` | 注意目录名有双空格 |
| WWII_the World at War | `CCM3/WWII_the World at War` | |

---

## 1. 编码(致命级别)

| 方向 | 编码 |
|---|---|
| 源 `.txt` `.biq` | WINDOWS-1252 |
| 目标 `.txt` | GB2312 |
| 目标 `.biq` | GBK(游戏引擎) |
| 行终止符 | CRLF (`\r\n`) |

### 1.1 编码安全硬规则

- **绝对禁止**对 GBK 字节直接做"中文字节替换"。必须 `bytes.decode('gbk') → 改文本 → bytes.encode('gbk')`
- 每次写回后**必须**通过 `validate.py` 校验:
  1. `bytes.decode('gbk')` 成功
  2. `\r\n` 数量与源 ±20% 之内
- **历史教训**:曾因 UTF-8 字节替换 GBK 文件导致全文件解码失败,不得不从备份恢复

### 1.2 .biq 字段宽度限制

中文(GBK 2 字节/字符)填入固定宽度字段时,**最多填 `field_width / 2` 个汉字**,剩余用 0x00 填充至原宽度。例如 32 字节字段最多 16 个汉字。

常见字段宽度:`24, 32, 40, 64, 128, 256, 640` 字节。

---

## 2. 不翻译的文件

| 文件/模式 | 处理 |
|---|---|
| `PediaIcons.txt` / `Pediaicons*.txt` / `pediaicons*.txt` | 原样复制(引擎依赖) |
| `Music.txt` / `music.txt` | 原样复制(MP3 文件名列表) |
| `Readme.txt` / `README.txt` | 不翻译(mod 作者说明) |
| 名称含 `credit` 的 | 不翻译(鸣谢) |
| `AoI Extras/`、`Text Extras/` 下辅助文件 | 不翻译 |
| `art/Units/*/Readme.txt`、`Wyrm.txt` 等艺术资源附注 | 不翻译 |

---

## 3. 翻译工作流(两阶段)

### Phase 1:翻译

- **一源 `^` 行 → 一译 `^` 行**(严格行数对齐源块)
- 子代理只管"忠实翻译"

### Phase 1.2:全文件行对行校验(Civilopedia.txt 必须)

**Phase 1.2 是 Phase 1 和 Phase 2 之间的强制校验阶段**,确保:
- 块行数严格对齐(`blocks_index.json` 的 `line_count` 与 src 一致)
- 块标记(`#XXX_YY`)逐字节匹配(src 啥样 dst 啥样)
- 注释行(`;`)保持英文不译
- `^*` 列表项前缀保留(`^` 不能丢)
- 不允许 subagent 压缩长段(严重不忠实:`src > 100 字符,dst < 25 字符`)
- 不允许截断(`dst 末尾 ... 而 src 无 ...`)
- 不允许 `^{X}` 误判为段落标题(`^A {X}...` 不是段落标题,整行应保留 `^`)
- 不允许 `^(空行)` → `(内容行)`(空行错位)

### Phase 1.2 经验教训(AOI Civilopedia.txt 实践)

**A. subagent 输出文件路径必须严格指定**

✅ **正确做法**:要求 subagent 用 **Python `open(path, 'wb')` 写入 `/tmp/opencode/civ_blocks/block_<NNNN>__<KEY>.txt`**(GBK + CRLF),**不**写到其他目录(否则会丢失)
- subagent 经常默认写到 `AoI/tmp/blocks/` 或 `AoI/text/Civilopedia.txt`(绕过块文件,导致 reassemble 无法包含)
- 报告"完成 20/20"不等于实际写入 20 个块,**必须用 `ls` 或读文件验证**

✅ **正确做法**:要求 subagent 输出 `Verified: N/N` 数字,主代理**强制检查实际写入情况**

❌ **错误**:subagent 报告"完成"但实际只写了 N/20

**B. subagent 易错的 ^ 符号处理**

1. **`^*` 列表项**:`^* Rival...` → subagent 易写成 `*$LINK...`(丢了 `^`)
2. **`^{X}` 段落标题**:subagent 易把 `^A {Military leader}` 误判为段落标题,导致 `^` 丢失
3. **`^` 续行**:src `^A B C`(段落标题+内容)应保留 `^`,但 subagent 可能误去 `^` 只翻译内容

**修复方法**:
```python
# 检查 src 是 ^X 但 dst 不是 ^Y
# 修复:在 dst 行首加 ^
if src_line.startswith('^') and not dst_line.startswith('^'):
    if src_line.startswith('^{') and dst_line.startswith('{'): continue  # 段落标题,去 ^ 正确
    if src_line.strip() == '^' and dst_line.strip() == '': continue  # 单独 ^ 行,应是空行
    dst_line = '^' + dst_line  # 修复
```

**C. extract_blocks.py 的 BLOCK_RE BUG**

❌ **问题**:`BLOCK_RE = r'^#(...)[A-Za-z0-9_]+'` 不允许空格
- `#GCON_Phony Wonders_NN` 被截断为 `#GCON_Phony`
- 28 个 Phony Wonders 块全部被错误归类

✅ **修复**:
```python
BLOCK_RE = re.compile(r'^#(PRTO|BLDG|GCON|TECH|TERR|GOVT|RACE|GOOD|RULE|ERAS|DIFF|ESPN|EXPR|CULT|LEAD|DESC_|GAME_)[A-Za-z0-9_ ]+')
```

**D. extract_blocks.py 的 KEY_RE BUG**

❌ **问题**:`KEY_RE = r'^(#[A-Za-z0-9_]+)'` 在 CRLF 文件中不匹配(`lstrip()` 不去 `\r`)

✅ **修复**:
```python
stripped = line.lstrip().rstrip('\r\n')
key_match = re.match(r'^(#[A-Za-z0-9_ ]+?) *$', stripped)
```

**E. reassemble.py 的编码 BUG**

❌ **问题**:`reassemble.py` 用 `open(path, 'r', encoding='utf-8')` 读块文件,但块文件是 GBK 编码,导致 UnicodeDecodeError

✅ **修复**:
```python
with open(path, 'rb') as f:
    raw = f.read()
try:
    content = raw.decode('gbk')
except UnicodeDecodeError:
    content = raw.decode('utf-8', errors='replace')
```

**F. 行数膨胀问题**

❌ **问题**:subagent 把 1 行 src 内容拆成多行 dst(如 `^A B C` 拆成 `^A` + `B` + `C`),导致 dst 行数 > src

✅ **修复方法 1**(在子代理 prompt 中强调):
```
**严格保持 src 行结构**!不要把 1 行拆成多行!
```

✅ **修复方法 2**(行数压缩):
```python
# 如果 dst > src,从后向前合并多余行
while len(dst) > src_count:
    if dst[-1].strip():
        dst[-2] += dst[-1]  # 合并到上一行
    dst.pop()
```

**G. GBK 字符兼容性**

❌ **问题**:subagent 输出含 UTF-8 字符(如 `"" '' — …`、西班牙语 `ñ`、德语 `ö/ä/ü`),GBK 不能编码

✅ **修复**(在写入前替换):
```python
replacements = {'“': '"', '”': '"', '‘': "'", '’': "'", '—': '-', '–': '-', '…': '...', 'ñ': '尼', 'ö': '欧', 'ü': 'u', 'ä': 'a', 'ß': 'β', '²': '2', '³': '3', 'é': 'e', 'É': 'E', 'â': 'a', 'í': 'i', 'ó': 'o', 'ú': 'u', 'Á': 'A', 'Ó': 'O', 'Ú': 'U', 'ô': 'o', '·': '·', '°': '°'}
for c, r in replacements.items():
    text = text.replace(c, r)
```

**H. 全角数字一致性**

✅ **postprocess 必须做**:
- 中文文本中 0-9 → ０-９
- 数字之间的 . → ．(中文上下文)
- 跳过 `$LINK<...=KEY>`(KEY 必须是英文标识符)

```python
def to_fullwidth_digits_and_punct(text: str) -> str:
    has_chinese = any('一' <= c <= '鿿' for c in text)
    if not has_chinese: return text
    # 行内含中文: 所有 0-9 → ０-９,数字间的 . → ．
    ...
```

❌ **注意**:不要改 `#XXX_YY` 中的数字(应该保留半角)

**I. 子代理报告与实际不符问题**

❌ **问题**:subagent 报告"Wrote 20, Verified 20/20"但实际只写了 5 个块到正确位置

✅ **修复**:
1. 每个 subagent prompt 末尾要求输出 `ls` 或具体文件路径验证
2. 主代理**必须自己跑检测**(`verify_translation_progress()`),不依赖 subagent 报告

**J. 英文残留扫描算法**(2026-09-01 新增)

❌ **问题**:Phase 1+1.2 后,dst 中仍残留 622 行英文(涉及 390 个块). 之前的扫描只看 `^` 开头的行,漏掉了:
- continuation 行(无 `^` 前缀但属于 src 同一逻辑行)
- 中英混合行(中文段中嵌入英文短语,扫描算法只看纯英文行)

✅ **正确扫描算法**:
```python
url_re = re.compile(r'https?://|\.com|\.net|\.org|\.php|\.html|\.fr', re.IGNORECASE)
ident_re = re.compile(r'^(GCON|BLDG|PRTO|TECH|TERR|GOVT|RACE|GOOD|TFRM|RULE|DESC)[A-Z_a-z]+')

for i, l in enumerate(dst_lines, 1):
    s = l.lstrip()
    if not s or s.startswith(('#', ';')) or ident_re.match(s) or url_re.search(s):
        continue
    if not re.search(r'[a-zA-Z]{3,}', s):
        continue
    
    content = re.sub(r'\$LINK<[^>]*>', '', s)
    has_chinese = any('一' <= c <= '鿿' for c in content)
    
    if not has_chinese:
        # 纯英文行 (≥ 5 字符)
        if len(content.strip()) >= 5:
            yield (i, l, 'pure')
    else:
        # 中英混合: 含 10+ 字符连续英文段落 (真英文残留)
        if re.findall(r'[a-zA-Z][a-zA-Z\s,\.\-\'&]{9,}', content):
            yield (i, l, 'mixed_long')
```

排除项:
- `#XXX` 块标识符
- `;` 注释 (英文, 不译)
- `GCON_/BLDG_/PRTO_/...` 引擎标识符 (索引列表)
- URL
- 短缩写 (< 4 字符)

**K. 直引号删除**(2026-09-01 巩固)

✅ Phase 1 翻译时, 删除原文中的直引号 `"..."`. 例:
- 原文: `Click $LINK<here=GCON_X>` to learn more.
- 译文: `点击 $LINK<此处=GCON_X>` 了解详情。
- 错误: 保留 `"..."` → `点击 "此处"` (多了引号)

### Phase 1.3: 英文残留批量修复 (新增阶段, 2026-09-01)

**Phase 1.3 是 Phase 1.2 之后的可选修复阶段**,针对 Phase 1+1.2 残留的英文行.

**触发条件**:
- Phase 1.2 完成后, 运行英文残留扫描算法(§ J), 得到 `en_residue_report.md`
- 总英文残留 > 50 行: 触发 Phase 1.3
- 总英文残留 < 50 行: 主代理手动修复

**Workflow**:

1. **扫描**: 运行 § J 算法, 输出 `en_residue_report.md`
2. **按块分组**: 根据 dst 行号, 找出每个英文行所属的 `#XXX_YY` 块
3. **抽取块**: 对每个含英文残留的块, 抽取 src + dst 到工作目录
   ```
   工作目录/
     #BLOCK_KEY_src.txt  (Windows-1252)
     #BLOCK_KEY_dst.txt  (GBK, 已有中文翻译)
     tasks.json          (块清单 + 行号映射)
   ```
4. **生成 batch prompts**: 每 6 个块一个 batch prompt, 包含关键规则 + src/dst 路径 + 输出路径
5. **分发 subagent** (6 个并发): 每个 subagent 处理 1 个 batch (6 个块)
   - 输入: src + dst 块文件
   - 任务: 保留已有中文翻译, 修复英文残留 (整行英文 / 段中嵌入英文)
   - 输出: `<BLOCK_KEY>_out.txt` (GBK + CRLF, 行数与 dst 严格一致)
   - 严格规则:
     - `$LINK<...=KEY>` KEY 不变
     - `#XXX` 标识符不变
     - `^` 行前缀保留
     - 中文数字 0-9 → ０-９
     - 专有名词保留英文 (人名, 地名, 武器型号)
     - 半角括号 → 全角
6. **主代理验证**:
   - 用 `ls` 确认所有 `_out.txt` 存在
   - 抽样验证内容正确性
7. **Reassemble**: 用 Python 脚本把 `_out.txt` 按块位置合并回 `Civilopedia.txt`
   - 按 `dst_start` 降序排序 (从后往前替换避免行号偏移)
   - 处理行数变化: subagent 可能合并/拆分行

**性能数据** (AOI 2026-09-01 实践):
- 622 行英文残留 → 390 块 → 65 batch → 11 轮 6 并发
- 总耗时: ~30 分钟
- 最终英文残留: 2 行 (合法: 舰名, 段标题)

### Phase 1.2 必做检测清单

完成 Civilopedia.txt Phase 1 后,**主代理必跑以下检测**:

```bash
# 1. validate.py
python3 tools/validate.py AoI/text/Civilopedia.txt --phase=translate
# 期望:Errors: 0, Warnings: 0

# 2. diagnose.py
python3 tools/diagnose.py /home/galahadl/文件/Civ3Mods/AOI/AoI/text/Civilopedia.txt AoI/text/Civilopedia.txt
# 期望:总问题 < 100(主要是索引列表的"英文残留"误报)

# 3. 行数对齐
# 期望:src 行数 = dst 行数

# 4. 块行数对齐(每个 idx 的 line_count)
python3 -c "
import json, os
src_lines = open('/home/galahadl/.../Civilopedia.txt','rb').read().decode('windows-1252').splitlines()
with open('/tmp/opencode/civ_blocks/blocks_index.json') as f: idx_data = json.load(f)
for b in idx_data:
    idx = b['idx']
    src_count = b['line_count']
    for f in os.listdir('/tmp/opencode/civ_blocks'):
        if f.startswith(f'block_{idx:04d}_'):
            text = open(f'/tmp/opencode/civ_blocks/{f}','rb').read().decode('gbk', errors='replace')
            if len(text.splitlines()) != src_count:
                print(f'idx={idx}: 不一致')
"
```

### Phase 1.2 失败模式与修复模式速查

| 失败模式 | 检测 | 修复 |
|---|---|---|
| 行数差 1-几十 | `len(dst_lines) != len(src_lines)` | 重新跑 `civ_fix_trailing_blanks.py` 补齐末尾空行 |
| `^*` 丢 `^` | `text.startswith('*') and not '^*'` | 行首加 `^` |
| `^X` 丢 `^` | `text starts with { without ^` | 行首加 `^` |
| `#XXX_YY` 全角数字 | `digit in (０-９)` | 替换为半角 |
| 段落被截断(`dst ends with ...`) | regex `\.\.\.$` | 重新翻译整段 |
| 段被合并(空行变内容) | regex `空行 → 内容` | 恢复空行 |
| GBK 字符失败 | `UnicodeDecodeError` | 替换 UTF-8 字符为 ASCII |

### Phase 2:分行(仅 Civilopedia.txt 需要)

- 仅 `Civilopedia.txt` 需要 Phase 2 分行(官方汉化证据:31-40 字区间有 2588 行集中分布)
- 其他文件(`diplomacy.txt`、`script.txt`、`labels.txt`)**不需要** Phase 2:
  - `diplomacy.txt`:官方汉化行长分布均匀(11-50 字都很多),无 30 字集中现象,行长自由
  - `script.txt`:官方汉化行长也自由
  - `labels.txt`:本来就短行
- **用户规则(2026-09-01 实际采用)**:全文件一次性跑 `apply_linebreak_v9.py`, 新行行首加 `^`
- 跑 `apply_linebreak.py <block>` 机械 30 字中点断行
- 应用空行规则、块首 6 空格缩进、段间空行

---

## 4. 块结构

源文件结构:

```
#BLDG_Palace            ← 块标记,# 后第一个词(标识符)不译
Name                     ← 块标题(译 2-6 字中文)
^                        ← 内容行前缀(必须保留)
内容行(可含 ^{...}, $LINK<...>, {xxx}, [xxx])
```

### 4.1 块标题

- `#XXX_*` 后面的"标题行"(通常 1-2 行)译为 2-6 字中文
- 多词标题用全角冒号「:」分隔(如"快捷键:单位指令")
- **不用英文冒号**

### 4.2 # 标记规则

- `#XXX` 中的 `XXX`(如 `BLDG_Palace`、`PRTO_Spearman`)是引擎标识符,**永不翻译**
- `#` 后**第一个词**不译,后续可译
- 例:`#comment Hello World` → `#comment 你好世界`

### 4.3 $LINK 规则

- `$LINK<显示名=目标>` 中"显示名"必译为中文
- `=` 后目标标识(`GCON_*`、`PRTO_*`、`BLDG_*`、`TECH_*`、`TERR_*`、`GOVT_*`)**原样保留**
- 例:`$LINK<Lewis Gun=PRTO_Lewis_Gun>` → `$LINK<路易斯机枪=PRTO_Lewis_Gun>`

---

## 5. 符号处理(强制)

### 5.1 必须 ASCII(绝对不能改!)

| 符号 | 用途 | 错误示例 |
|---|---|---|
| `{}` | 粗体标记 | ❌ 改成【】 |
| `[]` | 斜体标记 | ❌ 改成【】 |
| `^` `^^` | 行前缀(新行/居中) | ❌ 改成全角 |
| `$NUM0` `$HEX0` | 数值替换 | ❌ 翻译前缀 |
| `$LINK0` `$LINK<...>` | 链接 | ❌ 翻译 `$LINK0` |
| `$DROPDOWN0` `$DROPLINK0` | 下拉 | ❌ 翻译前缀 |
| `$PLAYERNAME1` `$NAME1` | 玩家名 | ❌ 翻译前缀 |
| `<...>` | 性别/复数替换 | ❌ 必须同行 |
| `#` 后第一个词 | 标识符 | ❌ 翻译标识符 |
| **窗口标题字符串** | advisor/UI 窗口标题 | ❌ 译中文 → 显示 ？？  |

#### 5.1.1 窗口标题保留 EN (2026-09-04 新增)

Civ3 advisor 视图窗口标题(如 #DOMESTIC_ADVISOR 块第 1 行)被 civ3Conquests.exe
用作 advisor 视图的窗口标题。该字符串不支持中文 DBCS 渲染,译为中文后游戏显示
8 个 ？？(或 7 个,取决于具体 advisor)。

**Conquests 汉化 (文明3汉化补丁/汉化/Conquests/Text/labels.txt) 保留 EN 的窗口标题**:

| 块 | 保留的 EN 字符串 |
|---|---|
| `#FOREIGN_ADVISOR` L951 | `FOREIGN ADVISOR` |
| `#DOMESTIC_ADVISOR` L1007 | `DOMESTIC ADVISOR` |
| `#MILITARY_ADVISOR` L1066 | `MILITARY ADVISOR` |
| `#CULTURE_ADVISOR` L1116 | `CULTURAL ADVISOR` |
| `#TRADE_ADVISOR` L1129 | `TRADE ADVISOR` |
| `#WONDER_WIN` L1182 | `WONDERS OF THE WORLD` |
| `#CAMPAIGN_RECORD` L1189 | `CAMPAIGNS` |
| `#DEMO_WIN` L1276 | `TOP 5 CITIES` |
| `#DEMO_WIN` L1277 | `DEMOGRAPHICS` |
| `#SCENARIO_WINDOW_LABELS` L1481 | `LOAD SCENARIO` |
| 无块 (UI 标签) | `PING` / `SUMMARY REPLAY` |

**mod 翻译必须**:
- AOI 译后 `AoI/text/labels.txt` 11 个被错译的行改回 EN (a4bef10 commit)
- 翻译新 mod 前必须扫描 Conquests 汉化 labels.txt 所有 EN 大写保留行,在 dst 中保持
- advisor 块内其他字段(如 "收入:" / "贸易情况")正常译中文


### 5.2 必须转换

| 原文 | 译文 | 备注 |
|---|---|---|
| 数字 `1,2,3,...` | `１,２,３,...` | **全角数字** |
| 半角括号 `(...)` | `（...）` | 全角 |
| 直引号 `"..."` | 直接删除 | 官方汉化 0/5190 行带引号;游戏对话框自带边框,无需引号 |
| 斜杠 `/` 在标题中 | `／` | 全角 |
| 斜杠 `/` 在普通文本中 | `/` | 保留 |

### 5.3 mod 名翻译(2026-08-24 统一)

| 原文 | 译文 | 备注 |
|---|---|---|
| `Age of Imperialism` | `帝国时代(AoI)` | AOI mod 主名,保留英文缩写以指明 mod |
| `Age of Imperialism Deluxe` | `帝国时代豪华版(AoI Deluxe)` | AOI Deluxe |
| `AoI`(独立出现) | `帝国时代(AoI)` | 文本中作为 mod 名 |
| `AoI v4.0` | `AoI v4.0` | 版本号保留(玩家识别) |
| `$AoI` | `$AoI` | 变量保留 |
| `帝国主义时代`(描述时代背景) | `帝国主义时代` | 不译(如 script.txt L550 描述历史时期) |

---

## 6. 分行规则(Phase 2)

### 6.1 30 字换行细则

- 中文 + 全角标点 = 1 字
- 英文/数字/字母 = 1 字
- `$LINK<...>` 中**只算"显示名"字数**,整个标记不计入行长
- 例:`$LINK<空中火炮的新 AI 寻路=GCON_New AI routine for landartillery>` 计 11 字
- 块标题、`^{...}`、`^[...]` 等特殊行**不强制** 30 字
- 列表项 `^*` 不强制 30 字
- 段落之间用空行分隔

### 6.2 空行规则

- 每个 `#块` 标记前留 1 空行(无论源文件原本几行)
- 块内空行按源文件结构保留
- 块首内容用 6 个空格缩进

### 6.3 分行粒度

- **按 #块 独立分行**:每个块一次 `apply_linebreak.py` + 一次 commit
- 分行方式:机械 30 字中点断行(优先句末标点 `。！？` `,` `;` `:`)
- 不可复现性 = 0:每次分行结果确定

### 6.4 Phase 2 工具迭代与必避坑 (2026-09-01 实践)

| 版本 | 问题 | 修复 |
|------|------|------|
| v5/v6 | `^` 双写 (`^^`) | 重新设计: `prefix + '^' + chunk` |
| v7 | 硬切英文单词 ("The" → "he", "Victoria Eugenia" → "Victoria Eug") | find_break_point 跳过 `[a-zA-Z]` 中间 |
| v8 | 硬切 `\x00LINK{idx}\x00` 占位符 (orphan `LINK7`) | find_break_point 跳过占位符中间 |
| **v9** | 全部修复, 当前推荐 | `/tmp/opencode/apply_linebreak_v9.py` |

**v9 核心逻辑**:
```python
def find_break_point(line, target=30):
    # 1. 句末标点 (>20<=35)
    # 2. 逗号 (>25<=35)
    # 3. 硬断 (跳过英文单词中间 + 占位符中间)
    if best < 0:
        best = min(target, len(line))
        while best > 0 and best < len(line):
            in_english = (re.match(r'[a-zA-Z]', line[best]) and 
                           best > 0 and re.match(r'[a-zA-Z]', line[best-1]))
            in_placeholder = False
            for m in PLACEHOLDER_RE.finditer(line):
                if m.start() < best < m.end():
                    in_placeholder = True
                    break
            if in_english or in_placeholder:
                best -= 1
                continue
            break
    return best
```

**用户规则(2026-09-01)**:
- **只分中文行** (含中文且 count_chars > 30)
- **分行后新行行首加 `^`** (无论原行是否带 `^`)
- 不切: `# 块标记`, `; 注释`, `^* 列表`, `^{段标题}$` (无后续), 纯英文行
- 不切: `$LINK<...>` 内部, `\x00LINK{idx}\x00` 占位符, 英文单词中间

### 6.5 subagent 批量分发规则 (2026-09-01 实践)

- **Phase 1.3** (英文残留修复): 6 个 subagent 并发, 每 agent 处理 6 个块
- **Phase 2** (分行): 全文件一次性, 不分发 subagent (主代理直接跑 `apply_linebreak_v9.py`)
- 总耗时: Phase 1.3 约 30 分钟 (65 个 batch × 6 并发), Phase 2 几秒

### 6.6 linebreak 验证标准

- `validate.py --phase=translate`: 0 errors, 0 warnings
- `validate.py --phase=linebreak`: 0 errors, warnings 数 < 2000 (按设计: 注释 + 段标题 + 标识符)
- 英文残留扫描 (§ J): 行数显著下降 (>50%) 或保持低值

---

## 7. 术语一致性

### 7.1 术语表强制使用

- 每个 mod 有独立 `GLOSSARY.md`
- 译前**必须查询**术语表
- 新术语译后追加写入
- 命中 → 强制复用

### 7.2 关键术语示例(必须复用)

**规格表字段**:
- Weight → 重量
- Crew → 乘员
- Armour → 装甲
- Armament → 武器
- Engine → 发动机
- Op.Range → 作战半径
- Speed → 速度

**单位/武器通用译名**:
- Mounted Unit → 骑乘单位
- Crusader → 十字军
- Pz.Kpfw.II/III → 二号/三号坦克
- Scorpion → 蝎式
- Scimitar → 弯刀
- Ferret → 雪貂
- Saladin → 萨拉丁
- Luchs → 山猫
- Greyhound → 灰狗
- Chaffee → 霞飞
- Sheridan → 谢里登
- Bradley → 布拉德利
- Whippet → 惠比特
- Skink → 石龙子
- Wirbelwind → 旋风
- Gepard → 猎豹
- Marder → 黄鼠狼
- Wespe → 黄蜂式
- Walker Bulldog → 沃克斗牛犬

**纯型号编号保留英文**:
- M113、BTR-60、Sd.Kfz.251、T-26、AMX-13、BRDM、BMP-1、Type 86/93/95
- Sherman、Panther、Tiger、Pz.Kpfw. 系列

### 7.3 术语表来源(优先级)

1. `文明3汉化补丁/汉化/Conquests/Text/*.txt` 已译样本
2. `文明3汉化补丁/汉化/civ3PTW/Text/*.txt` 已译样本
3. AI 训练数据(三国志/文明系列官方中文)
4. 跨 mod 已译项(其他 mod 仓库的 GLOSSARY)
5. 新术语由 AI 推荐,写入 `LOW_CONFIDENCE_REPORT.md`

---

## 8. 子代理使用规范

每个 #块 = 一个独立子代理调用。**绝对禁止**子代理跨块上下文。

### 8.0 并发规则 (2026-09-01 实践)

- **批量分发时必须并发**: 用户要求 6 个 subagent 并发时, 必须在**单次消息**内发起 6 个 task 调用
- ❌ 顺序发起: 每次返回结果后再发下一个 (低效, 实际只跑了 1 个并发)
- ✅ 单消息并发: 在一个 message 中包含 6 个 task 调用 (系统并行处理)

示例 (6 并发):
```python
# 单条消息内同时发起 6 个 task
task(batch_001)
task(batch_002)
task(batch_003)
task(batch_004)
task(batch_005)
task(batch_006)
# 一次性返回所有结果
```

### 8.1 子代理输入模板

```json
{
  "source_block": "#PRTO_Spearman\n^{...}\n^...",
  "source_lines": "100-132",
  "glossary_excerpt": ["Spearman → 长矛兵", "..."],
  "rules_excerpt": "关键规则 5 条",
  "style_anchors": ["block_0050_translated.txt", "block_0120_translated.txt"]
}
```

### 8.2 子代理输出格式

```json
{
  "translated": "<完整译文,行数与源块严格一致>",
  "new_terms": [{"source": "...", "translation": "...", "confidence": "high|low"}]
}
```

### 8.3 子代理绝对不要做

- ❌ 修改 `$LINK<...=KEY>` 中 `=` 后的 KEY
- ❌ 把 `{}` 改成全角 `【】`
- ❌ 翻译 `#XXX_YY` 中的标识符
- ❌ 删掉 `^` 前缀
- ❌ 把数字留半角
- ❌ 自主换行(行长自由)
- ❌ 看其他块(只译本块)

---

## 9. 防漂移 5 层防御

| 层 | 工具 | 触发 | 作用 | 阻断? |
|---|---|---|---|---|
| L1 翻译校验 | `validate.py --phase=translate` | 每块 Phase 1 | GBK/标记/$LINK/{}/数字/[] 去除 | 阻断 commit |
| L1 分行校验 | `validate.py --phase=linebreak` | 仅 Civilopedia 每块 Phase 2 | 30 字/空行/缩进 | 阻断 commit |
| L2 术语缓存 | `term_cache.py` | 每块 | 强制术语复用 | 不阻断,提示 |
| L3 重读规则 | `refresher.sh` | 每 50 块 | 重置规则手感 | 不阻断,提醒 |
| L4 一致性 | `consistency_check.py` | 每 50 块 | 跨块审计 | 不阻断,出报告 |
| L5 低置信度 | `LOW_CONFIDENCE_REPORT.md` | 每块 | 集中暴露风险 | 不阻断 |

### 9.1 检查点节奏

```
块 #1    : validate(translate) + commit + (Civilopedia 才) validate(linebreak) + commit
块 #2-50 : 累积
块 #50   : refresher + consistency_check + 用户抽查  ← 检查点 1
块 #100  : 全文件 validate + 长 diff 自查
块 #200  : 漂移决策点(评估 + 调整策略)              ← 决策点 1
块 #250+ : 按节奏推进
块 #500  : 用户集中审核                             ← 检查点 2
```

---

## 11. Git 工作流

- 每个 mod 一个独立仓库,根目录 `Translated/<MOD>/.git`
- 主分支 `main`,线性提交
- 每块 2 个 commit(翻译 + 分行)
- pre-commit hook 强制跑 `validate.py`(对应阶段)
- 不强推、不强 rebase(除非必要)
- 不 merge 到其他分支(单分支线性)

### 11.1 commit message 规范

```
<MOD>/<file>: #XXX_YY (lines ~AAA-BBB)
perf(<MOD>/<file>): linebreak #XXX_YY
docs(<MOD>): amend AGENTS.md
chore(<MOD>): init translation repo
```

---

## 12. 工具脚本入口

```bash
# 完整译一个块
./tools/wrap.sh translate <MOD>/<file> <block_idx>

# 仅分行
./tools/wrap.sh linebreak <MOD>/<file> <block_idx>

# 校验
./tools/wrap.sh validate <MOD>/<file> [--phase=translate|linebreak]

# 检查点(refresher + consistency_check)
./tools/wrap.sh checkpoint <MOD>/<file>

# 初始化术语表
python3 tools/build_glossary.py --mod <MOD>

# 抽取所有块(预演)
python3 tools/extract_blocks.py <MOD>/<file> [--preview]
```

### 12.1 BIQ 翻译工具 (新增)

```bash
# 抽取 BIQ 所有可翻译字段为 JSON
python3 tools/biq/biq_patch.py extract <input.biq> <output.json>

# 从翻译 JSON 重建 BIQ (字段宽度不变, 只改字符串内容)
python3 tools/biq/biq_patch.py rebuild <input.biq> <translations.json> <output.biq>

# 字段级对比两个 BIQ (用于 Conquests 汉化样本验证)
python3 tools/biq/biq_patch.py validate <biq1.biq> <biq2.biq>
```

BIQ 工具基于 ConquestsEditor1.51 decompiled source (IO.java) 精确字段定义,
支持 BLDG/CTZN/CULT/DIFF/ERAS/ESPN/EXPR/GOOD/GOVT/RULE/PRTO/RACE/TECH/TFRM/TERR/WSIZ/GAME/LEAD 等所有 sections。

详见 `tools/biq/README.md` (如存在) 或源码。

---

## 12.2 BIQ 翻译工作流(新增)

### BIQ 文件格式 (基于 ConquestsEditor1.51 decompiled source)

**文件结构**:
```
文件头 (736 bytes):
  0x00-0x03: verString (4 bytes "BICX")
  0x04-0x07: "VER#" (4 bytes)
  0x08-0x1B: 4 misc ints (16 bytes)
  0x1C-0x1F: majorVersion (4 bytes)
  0x20-0x23: minorVersion (4 bytes)
  0x24-0x2A3: description (640 bytes string)
  0x2A4-0x2DF: title (64 bytes string)
  0x2E0 起:sections

每 section:
  magic (4 bytes) - 'BLDG', 'PRTO', etc.
  numRecords (4 bytes)
  records: numRecords 个, 每 record 格式:
    fileDataLength (4 bytes int) - record 总字节数 (不含 fileDataLength 本身)
    data[fileDataLength bytes] - 固定/变长字段
```

**关键约定**:
- `civilopediaEntry` / `civ` 字段(32 bytes)是**内部 KEY**, **永不翻译**
- 所有 int 字段(**数值**)、bytes 字段、文件名等**永不翻译**
- 字符串字段:`name`, `description`, `eraName`, `cityName[]`, `leaderName`, `leaderTitle`,
  `adjective`, `civilizationName`, `noun`, `pluralName`, `landmarkName`, `order`,
  `maleRulerTitle1-4`, `femaleRulerTitle1-4`, `researcher1-5` 需翻译

### BIQ 翻译步骤

**Step 1 — 抽取**:
```bash
python3 tools/biq/biq_patch.py extract <input.biq> <fields.json>
```
输出 JSON 结构:
```json
{
  "header": {...},
  "sections": {
    "BLDG": {
      "num_records": 256,
      "records": {
        "0": {"name": "Capital", "_ints_v1": "...", ...},
        ...
      }
    },
    "RACE": {
      "num_records": 32,
      "records": {
        "0": {
          "cityName": ["...", "..."],
          "leaderName": "...",
          "adjective": "...",
          ...
        }
      }
    }
  }
}
```

**Step 2 — 翻译 (并发 subagent)**:
1. 按 section + chunk_size 拆分 JSON 为 batches (建议每个 batch 50-80 records)
2. **单条消息内并发 6 个 subagent** (AGENTS.md § 8.0),每个 subagent:
   - 读 `/tmp/opencode/biq_batches/batch_NNN_<SEC>.json`
   - 翻译所有可翻译字段为简体中文
   - 写回 `/tmp/opencode/biq_batches/batch_NNN_<SEC>_zh.json` (**UTF-8**)
3. 主代理**必须用 `ls` 验证** _zh.json 存在, 不能只信 subagent 报告
4. 字段宽度限制 (GBK 2 bytes/汉字):
   - name/civName(32 bytes): 最多 16 汉字
   - adjective/noun(40 bytes): 最多 20 汉字
   - description/eraName(64 bytes): 最多 32 汉字
   - cityName(24 bytes): 最多 12 汉字

**Step 3 — 合并 + rebuild**:
```bash
python3 tools/biq/biq_patch.py rebuild <input.biq> <merged_translations.json> <output.biq>
```
输出 BIQ 文件 (uncompressed) 写入 `Translated/<MOD>/<MOD>/<file>_zh.biq`

**Step 4 — 验证**:
- GBK decode 所有翻译字段成功
- 字段宽度 ≤ 原始宽度 (中文 GBK 2 字节/字, 32 bytes 字段最多 16 汉字)
- `civilopediaEntry` 字段值不变(应与 `Civilopedia.txt` 的 `#XXX_YY` 块一一对应)
- 抽样: 解析 rebuilt BIQ, 确认关键字段(name, civName, leaderName)已翻译

### BIQ 翻译经验教训 (2026-09-02 AOI 实践)

1. **GBK 编码兼容**:parser 先尝试 GBK decode,失败 fallback cp1252。
   混合 GBK/latin1 的 mod 文件常见(尤其末尾有 0xa3 0x80 等无效序列)。
2. **padding garbage**: 字符串字段尾部 0x00 和 0xCC (MSVC debug heap) 都应 rstrip。
3. **array count 字段**: `_ints_vXXX` 字段聚合时, 后续 array 引用会失败, 应单独提取。
4. **int → int signed**: numCities 等用 `int.from_bytes(..., signed=True)`,否则
   -1 会被读为 4294967295 导致 array size 灾难。
5. **array size mismatch**: 官方汉化可能改 numCities (e.g. Conquests Chinese 加了 23 个城市),
   rebuild 时需截断到 EN 实际数组大小, 否则记录错位。
6. **AoI MOD 中 RACE 字段翻译** (AOI 实例):
   - `leaderName`, `leaderTitle`, `adjective`, `civilizationName`, `noun`, `cityName[]`,
     `militaryLeader[]`, `scientificLeader[]` 都需翻译
   - `civ` 字段保持英文 (内部 KEY)

---

## 13. 禁止行为(终极清单)

- ❌ 修改源 mod 文件(只读!)
- ❌ 对 GBK 字节做"中文替换"
- ❌ 把 `{}` 改成全角符号
- ❌ 翻译 `$LINK<...=KEY>` 中 `=` 后的 KEY
- ❌ 翻译 `#XXX_YY` 中的标识符
- ❌ 把数字留半角
- ❌ 全局扫描文件"修复"所有问题(只处理当前块)
- ❌ 用未通过 validate 的内容 commit
- ❌ 跳过子代理直接翻译(主代理不可亲自译大块)
- ❌ 漂移迹象出现时不触发 refresher.sh
- ❌ 拆分仓库(每个 mod 一个独立仓库)
- ❌ 删除 git 历史

---

## 14. 参考资源

- `文明3汉化补丁/汉化/Conquests/Text/script.txt` 第 12-150 行 → 翻译规则详细说明
- `文明3汉化补丁/汉化/Conquests/Text/Civilopedia.txt` → 风格样本
- `仅供参考.md`(项目根目录) → 历史经验教训
- `ConquestsEditor1.51/decompiled/` → .biq 解析逻辑参考

---

## 15. 文档维护

- **当前版本**:v6 · 2026-09-02(BIQ 翻译工具链 + BIQ 工作流)
- **变更记录**:
  - v6 · 2026-09-02 新增 § 12.1 BIQ 翻译工具脚本入口, § 12.2 BIQ 翻译工作流 (基于 ConquestsEditor source 字段定义, AOI mod 验证通过)
  - v5 · 2026-09-01(Phase 1.3 英文残留修复 + Phase 2 v9 工具整合)
  - v4 · 2026-08-25 Phase 1.2 经验教训整合 (308 块补漏)
  - v4 · 2026-09-01 增补 § J (英文残留扫描算法), § K (直引号删除)
  - v4 → v5 · 2026-09-01 新增 Phase 1.3 阶段 (§ 3), Phase 2 v9 工具迭代 (§ 6.4), 子代理并发规则 (§ 8.0)
  - v3 · 整合工作流讨论,加两阶段方案、5 层防御、子代理规范
  - v2 · 历史版本(详见 仅供参考.md)
- **同步策略**:每 mod 仓库初始化时从本文档复制
- **变更流程**:任何规则变更 → 改本文档 → git commit `docs: amend AGENTS.md` → 同步所有仓库

---

## 速查卡(打印或贴显示器)

```
✅ 译前  :查术语表 (GLOSSARY.md)
✅ 译中  :子代理,只译本块,不分行
✅ 译后  :validate --phase=translate → commit
✅ 分行  :apply_linebreak_v9.py (新行加 ^) → validate --phase=linebreak → commit
✅ 残留  :Phase 1.3 - 扫描英文残留 → 6 并发 subagent 修复
✅ 每50  :refresher + consistency_check + 抽查
✅ 低置信:写 LOW_CONFIDENCE_REPORT.md

❌ 不改  :GBK 字节直接替换
❌ 不改  :{} → 全角
❌ 不改  :$LINK<...=KEY> 的 KEY
❌ 不改  :#XXX_YY 标识符
❌ 不改  :数字 → 半角
❌ 不改  :源 mod 文件
❌ 不硬切:$LINK<...> / 英文单词 / 占位符
```