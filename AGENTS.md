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
- **不强制 30 字换行**——行长自由发挥
- **不强制空行规则**——由 Phase 2 应用
- 子代理只管"忠实翻译"

### Phase 2:分行(仅 Civilopedia.txt 需要)

- 仅 `Civilopedia.txt` 需要 Phase 2 分行(官方汉化证据:31-40 字区间有 2588 行集中分布)
- 其他文件(`diplomacy.txt`、`script.txt`、`labels.txt`)**不需要** Phase 2:
  - `diplomacy.txt`:官方汉化行长分布均匀(11-50 字都很多),无 30 字集中现象,行长自由
  - `script.txt`:官方汉化行长也自由
  - `labels.txt`:本来就短行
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

### 4.4 段落标题 `^{...}`

- 源中 `^{段落标题}` → `{段落标题}`(去掉 `^` 前缀)
- 例:`^{Settler / Worker Actions}` → `{移民/工人指令}`
- **注意**:`{...}` 必须是 ASCII 半角(粗体标记),不是全角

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

**`[xxx]` 斜体规则**:翻译时**保留为 ASCII**(斜体汉字游戏内可读性差,但既有汉化实测 0/313,100% 保留原样)。例:`Only [ground] units...` → `只有[地面]部队...`。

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

- **当前版本**:v3 · 2026-08-24
- **变更记录**:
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
✅ 分行  :apply_linebreak → validate --phase=linebreak → commit
✅ 每50  :refresher + consistency_check + 抽查
✅ 低置信:写 LOW_CONFIDENCE_REPORT.md

❌ 不改  :GBK 字节直接替换
❌ 不改  :{} → 全角
❌ 不改  :$LINK<...=KEY> 的 KEY
❌ 不改  :#XXX_YY 标识符
❌ 不改  :数字 → 半角
❌ 不改  :源 mod 文件
```