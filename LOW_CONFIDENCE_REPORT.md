# AOI 低置信度译文报告

> AI 翻译时遇到的不确定项集中记录。**不阻断流水线**,仅暴露风险。

## 格式

```markdown
## <MOD>/<file> #XXX_YY (lines ~AAA-BBB)

### ⚠️ 人名/地名/型号
| 原文 | AI 推荐译文 | 原因 | 建议 |
|---|---|---|---|

### ⚠️ 多义词
| 原文 | 上下文 | AI 采用 | 备选 |
|---|---|---|---|
```

(待翻译过程中追加)

## AOI/Civilopedia.txt batch_13_sa_1 (idx 1323-1342)

### ⚠️ 术语翻译
| 原文 | AI 采用 | 原因 | 备选 |
|---|---|---|---|
| Chasseurs Alpins | 阿尔卑斯猎兵 | GLOSSARY 既有译法 | — |
| Tirailleurs Sénégalais | 塞内加尔狙击兵团 | 历史专用术语 | 也可保留音译 |
| Chasseurs d'Afrique | 非洲猎骑兵 | 直译+音译 | — |
| Légion Étrangère | Légion Etrangère(去掉 É 字符) | GBK 不支持 É,使用 ASCII E 替代 | 也可译「外籍兵团」 |
| Spahis | 斯帕希骑兵 | 北非骑兵音译 | — |
| Sidi-Bel-Abbès | 西迪贝勒阿巴斯 | 阿尔及利亚地名音译 | — |
| Morhange (kavallerie 引用) | 莫朗日 | 法语地名音译 | — |
| Stosstruppen / Sturmtruppen | 突击部队 | 既有 AOI 资料译法 | 也可音译"施图姆特鲁普" |
| Sturmbatallione | 突击营 | 既有 AOI 资料译法 | — |
| Kaiserliche Marine | 德意志帝国海军 | 德语海军机构标准译名 | 也可保留德文 |

### ⚠️ 地名与人名处理
| 原文 | AI 采用 | 说明 |
|---|---|---|
| Veurne (比利时) | 弗尔讷 | 法语/佛拉芒语双语地名,采用法语形式 |
| Dixmude / Diksmuide | 迪克斯梅德 | 历史名城,法语/佛拉芒语双语,采用通用译名 |
| Lo-Reninge | 洛尔宁日 | 比利时地名音译 |
| Merkem | 梅尔克姆 | 比利时地名音译 |
| Potyse | 波蒂斯 | 比利时地名音译 |
| Dixmude | 迪克斯梅德 | 同上 |
| Furnes (Veurne 的法语名) | 弗尔讷 | — |
| Longchamp | 隆尚 | 巴黎地名音译 |
| Casablanca | 卡萨布兰卡 | 摩洛哥地名标准译名 |
| La force noire | 黑色力量 | 法语书名直译 |
| L'armée nouvelle | 新军 | 法语书名直译 |

### ⚠️ 格式处理
| 原文位置 | AI 处理 | 说明 |
|---|---|---|
| DESC_PRTO_Sturmtruppen 长行 | 单行保留(与源行结构 1:1 对齐) | 源 L4 是 1000+ 字符单行,译文同样 1 行 |
| DESC_PRTO_French_Colonial_Infantry 列表项 | 每项 1 行(与源 1:1 对齐) | 源 5 个 —/^- 列表项,译文同样 5 行 |
| DESC_PRTO_Senegalese_Infantry 单行 | 单行 1380 字符保留 | 与源结构 1:1 对齐 |
## AOI/Civilopedia.txt batch_13_sa_4 (idx 1383-1402)

### ⚠️ 术语翻译
| 原文 | AI 采用 | 原因 | 建议 |
|---|---|---|---|
| Force Publique (FP) | 公共部队 | 法语直译"Public Force",官方比利时殖民军名称 | 也可保留音译"福斯普布里" |
| La Plata | 拉普拉塔 | GLOSSARY 既有译法 | — |
| KNIL (Koninklijk Nederlandsch-Indisch Leger) | KNIL 总部 / 荷属东印度奇观 | 缩写保留,描述译出 | — |
| KNIL Infantry 1895 | KNIL 步兵 １８９５ | 同上 | — |
| KNIL HQ | KNIL 总部 | 简称,显示名简短 | — |
| Dutch East Indies | 荷属东印度 | 历史标准译名 | — |
| Force Publique HQ | 公共部队总部 | 直译 | — |
| Peruvian component of La Plata | 秘鲁,属拉普拉塔阵营 | AOI 多国阵营设定 | — |
| Belgium | 比利时 | 既有译法 | — |
| Netherlands / Lowlands | 尼德兰 / 荷兰 | GLOSSARY | 二者皆用,视上下文 |
| Industry (资源) | [工业] | 既有译法 | — |
| Colonialism (资源) | [殖民主义] | 既有译法 | — |

### ⚠️ DESC_PRTO_Lewis_Gun_Belgian 技术细节
| 原文 | AI 采用 | 原因 |
|---|---|---|
| Tubular cooling shroud | 宽大的管状散热套筒 | 直译 |
| Top mounted drum magazines | 顶置的弹鼓供弹 | 直译 |
| Clash of personalities | 人事冲突 | 意译 |
| Issued in droves to soldiers on the Western Front | 在西线战场上被大量配发给士兵 | 直译+意译 |

### ⚠️ 段落标题
| 原文 | AI 采用 | 说明 |
|---|---|---|
| ^{Dutch Cavalry:} | ^{荷兰骑兵:} | 段落标题,保留 `^` 前缀(既有汉化做法) |
| ^{Dutch Colonial Cavalry:} | ^{荷兰殖民地骑兵:} | 同上 |
| ^{General Characteristics}: | ^{总体特性}: | 既有汉化译法 |
| ^{Bonuses:} | ^{加成:} | 既有汉化译法 |
| ^{Total Hit Points @ Regular:} | ^{常规总生命值:} | 既有汉化译法 |

### ⚠️ 段落结构
| 原文位置 | AI 处理 | 说明 |
|---|---|---|
| DESC_PRTO_Lewis_Gun_Belgian L19496 | 单行保留(约 290 字) | Phase 1 不强制 30 字分行 |
| DESC_PRTO_Belgian_Infantry_WW1 L19525-19527 | 拆为 2 段(源已分 2 段) | 与源 1:1 对齐 |
| DESC_PRTO_Force_Publique L19542 | 单行保留(约 280 字) | 与源 1:1 对齐 |
| PRTO_Dutch_Cavalry L19599-19607 | 多行段落标题格式 | 与源 1:1 对齐(^{荷兰骑兵:} 等) |

### ⚠️ 句末标点
| 原文 | AI 采用 | 说明 |
|---|---|---|
| (More...) | (More...) | 保留英文不译 |
| (Industry) | [工业] | 资源标记改用 [] |
| "(13 kg)" | （１３ 公斤） | 全角括号 + 全角数字 |
