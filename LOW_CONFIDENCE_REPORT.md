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

## AOI/Civilopedia.txt batch_14_sa_3 (file idx 1463-1482, blocks[1462-1481])

### ⚠️ 术语翻译
| 原文 | AI 采用 | 原因 | 备选 |
|---|---|---|---|
| Blitz / GCON_Blitz_Attack | 闪电攻击 | 既有汉化译法 (1466/1470/1472/1474) | 也可「急袭」 |
| Amphibious / GCON_Amphibious_Attack | 两栖攻击 | 既有汉化译法 (1472/1474) | — |
| Pillage / GCON_Pillage | 掠夺 | 既有汉化译法 (1472/1474) | — |
| Ignore movement costs / GCON_Ignore | 无视移动消耗 | 既有汉化译法 (1472/1474) | — |
| Army Eligible / GCON_Army_Eligible | 适建军团单位 | 既有汉化译法 (1462-1466/1468/1476) | 也可「可加入军团」 |
| Zone of control / GCON_ZOC | 控制范围 | 既有汉化译法 (1476/1478/1480) | — |
| Return Fire / GCON_Return_Fire | 还击 | 既有汉化译法 (1476/1478/1480) | — |
| Total Hit Points @ Regular | 常规总生命值 | 既有汉化译法 | — |
| (Industry) resource | [工业]资源 | 资源标记改用 [] (1466/1468/1470) | — |
| minor countries / GCON_Neutral_Powers | 次要国家 | 中立国概念 | — |
| United States Marine / USMC | 美国海军陆战队 | 标准译名 (1472/1473/1474/1475) | — |
| Battle of Belleau Wood | 贝洛伍德战役 | 一战著名战役 (1475) | — |
| Teufelhunden / Devil Dogs | 「Teufelhunden」/「Devil Dogs(恶魔犬)」 | 直译+保留德文 (1475) | — |
| Schwarzlose MG | 施瓦茨洛泽机枪 | 奥匈机枪音译 (1478/1480/1481) | — |

### ⚠️ 段落结构
| 原文位置 | AI 处理 | 说明 |
|---|---|---|
| PRTO_Tibetan_Rifleman (1462) | 11 行 1:1 对齐 | 源 8 内容 + 3 空白 |
| PRTO_Tibetan_Infantry (1463) | 15 行 1:1 对齐(含乌拉圭分隔符) | 源 11 内容 + 4 空白 |
| DESC_PRTO_US_Infantry (1467) | 18 行 1:1 对齐 | 10+1+2+1+3 行 |
| DESC_PRTO_US_Infantry_WW1 (1469) | 22 行 1:1 对齐 | 3+1+4+1+9+3 |
| DESC_PRTO_US_Marine_WW1 (1475) | 18 行 1:1 对齐 | 含两个分隔符 |
| DESC_PRTO_Maxim_Export (1477) | 27 行 1:1 对齐 | 9+1+1+1+7+3+1+3 |
| DESC_PRTO_Schwarzloze (1481) | 17 行 1:1 对齐 | 12+2+1+2 含布尔分隔符 |

### ⚠️ 数值格式
| 原文 | AI 采用 | 说明 |
|---|---|---|
| 7.92x57mm | 7.92x57毫米 | 半角数字在 CJK 邻接时才全角化 (auto-converter 行为) |
| 13,214 | １３,２１４ | 全角数字 + 半角逗号 |
| M.07/12 | M.07/12 | 型号保留 |
| Toggle-delayed blowback | 肘节延迟后坐 | 技术术语意译 (1481) |
| 250-round fabric belt | ２５０ 发织物弹带 | 弹药带单位 |
| 250-round magazine fabric belt | ２５０ 发弹带 | 同上 (1481) |

### ⚠️ 段落标题与分隔符
| 原文 | AI 采用 |
|---|---|
| ^{Bonuses:} | ^{加成:} |
| ^{U.S. Infantry:} | ^{美国步兵:} |
| ^{U.S. Cavalry:} | ^{美国骑兵:} |
| ^{General Specifications:} | ^{总体规格:} |
| ^{Total Hit Points @ Regular:} | ^{常规总生命值:} |
| URUGUAYAN GROUND UNITS (1463 分隔符) | 乌拉圭地面单位 |
| USA GROUND UNITS (1465 分隔符) | 美国地面单位 |
| MACHINE GUN UNITS (1475 分隔符) | 机枪单位 |
| NON-COLONIAL MG UNITS (1475 分隔符) | 非殖民地机枪单位 |
| AUSTRO-HUNGARY MG UNITS (1477 分隔符) | 奥匈帝国机枪单位 |
| BOER MG UNITS (1481 分隔符) | 布尔机枪单位 |

## AOI/Civilopedia.txt batch_14_sa_1 (idx 1423-1442)

### ⚠️ 术语翻译
| 原文 | AI 采用 | 原因 | 备选 |
|---|---|---|---|
| Blitz / GCON_Blitz_Attack | 急袭 | 既有汉化多块用此(1402/1257/1262) | 也可「闪电攻击」「闪电战」 |
| Camel Cavalry | 骆驼骑兵 | 既有译法 | — |
| Cossack / Cossacks | 哥萨克 | 标准音译 | — |
| Leib-Guards | 近卫军 | 标准译法 | 也可保留「Leib-Guards」 |
| Leibwaechter | 「亲卫」 | 德语意译(原意:亲卫队) | — |
| Konvoi | Konvoi | 俄语专用术语,保留原拼写 | 也可译「护卫队」 |
| Host (Cossack community) | 「扎莫日」 | 哥萨克社区音译 | 也可保留 Host |
| Tanneberg | 坦能堡 | 历史战役名,既有译法 | — |
| Lodz | 洛兹 | 波兰城市标准译名 | — |
| Women's Death Battalion | 「妇女敢死营」 | 历史专用名 | — |
| Kerenski Offensive | 克伦斯基攻势 | 历史战役名,音译人名 | — |
| Rossiyskaya Imperiya | 罗斯西斯卡亚·因佩里亚 | 俄语音译 | 也可仅音译「罗斯帝国」 |

### ⚠️ mod 名处理
| 原文 | AI 采用 | 原因 |
|---|---|---|
| Russia in AoI (1433/1435/1437/1439/1441) | 帝国时代(AoI) | 文本中作 mod 名,统一替换 |
| AoI 字段宽度 | 直接采用 | 7 字符,在 64 字节字段宽度内 |

### ⚠️ 段落结构
| 原文位置 | AI 处理 | 说明 |
|---|---|---|
| PRTO_Russian_Infantry (1433/1437) | 双单位描述保留 | 源结构含俄军步兵+俄军殖民地步兵 |
| DESC_PRTO_Russian_Cavalry (1442) | 22 行 3 段 | 严格源行数对齐 |
| DESC_PRTO_Russian_Inf_WW1 (1440) | 18 行 4 段 | 严格源行数对齐 |

### ⚠️ 句末标点
| 原文 | AI 采用 | 说明 |
|---|---|---|
| "Cossacks" (1441) | 「哥萨克」 | 全角「」 |
| "body-guards" (1436) | 「亲卫」 | 全角「」 |
| 'Leibwaechter' (1436) | 「Leibwaechter」 | 全角「」 |

## AOI/Civilopedia.txt batch_14_sa_4 (idx 1483-1502)

### ⚠️ 术语翻译
| 原文 | AI 采用 | 原因 | 备选 |
|---|---|---|---|
| Maschinengewehr | 马克西姆机枪(MG X) | 德语机枪型号 (1483-1488) | 保留德文也可 |
| Boers | 布尔 | 布尔共和国 (1483-1488) | — |
| MG 08/15 | MG 08/15 式机枪 | 通用名 (1485/1486) | — |
| MG 08/18 | MG 08/18 式机枪 | 通用名 (1487/1488) | — |
| Maxim (Gun) | 马克西姆机枪 | 既有汉化译法 (1489/1490) | — |
| Vickers (Machine Gun) | 维克斯机枪 | 既有汉化译法 (1491/1492) | — |
| Lewis Gun | 路易斯机枪 | 既有汉化译法 (1493-1498) | — |
| Hotchkiss M1897/M1914 | 哈奇开斯 M1897/M1914 机枪营 | 既有汉化译法 (1499-1502) | — |
| Zone of control | 控制范围 | 既有汉化译法 | — |
| Return Fire bonus | 还击加成 | 既有汉化译法 | — |
| Total Hit Points @ Regular | 常规总生命值 | 既有汉化译法 | — |
| Sturmtruppen | 突击工兵 | 既有 AOI 资料译法 | 也可「风暴突击队」 |
| Australian | 澳大利亚 | GOOD 标识 (1493) | — |
| Canada | 加拿大 | GOOD 标识 (1495) | — |
| British LMG Mfg Plant | 英国轻机枪制造厂 | 建筑标识 (1497) | 也可「工厂」 |
| water-cooled | 水冷 | 武器术语 | — |
| air-cooled | 气冷 | 武器术语 | — |
| toggle lock | 肘节闭锁 | 武器机械术语 | — |
| toggle-delayed blowback | 肘节延迟后坐 | 武器机械术语 | — |
| evaporative cooling system | 蒸发冷却系统 | 武器术语 | — |
| recoil with gas boost | 后坐加燃气助推 | 武器机械术语 | 也可「后坐+气体增压」 |
| recoil operated | 后坐式 | 武器机械术语 | — |
| Lewis Automatic Machine Rifle | 路易斯自动机枪 | 历史专有名称 | — |
| Sturmtruppen | 突击工兵 | 一战德军精锐步兵 | 也可「施图姆特鲁普」 |
| Hotchkiss et Cie | 哈奇开斯公司 | 法国武器公司 | — |
| Baron A Odkolek von Augeza | 奥德科勒克·冯·奥格扎男爵 | 维也纳发明家 | 音译 |

### ⚠️ 段落结构
| 原文位置 | AI 处理 | 说明 |
|---|---|---|
| PRTO_MG_08/15/18_Boer (1483-1488) | 9/20 行 1:1 对齐 | 8+1, 17+3 含布尔分隔符 |
| PRTO_Maxim_GB (1489/1490) | 9/23 行 1:1 对齐 | — |
| PRTO_Vickers (1491/1492) | 11/16 行 1:1 对齐 | 含备注行 |
| PRTO_Lewis_Gun_Aussie/Canada/British (1493-1498) | 9/19/9/19/9/23 行 | 含 FRENCH 分隔符 |
| PRTO_Hotchkiss_M1897/M1914 (1499-1502) | 9/15/9/17 行 | — |

### ⚠️ 数值格式
| 原文 | AI 采用 | 说明 |
|---|---|---|
| 7.92x57mm | 7.92×57 毫米 | 中文乘法符号 |
| 250-round fabric belt | ２５０ 发织物弹带 | — |
| 250-round canvas belt | ２５０ 发帆布弹带 | Vickers |
| 250-round articulated metal belt | ２５０ 节式金属弹带 | Hotchkiss |
| .303 British | .303 英制 | 英制弹药 (1492) |
| 7.7 mm | 7.7 毫米 | — |
| M.07/12 | M.07/12 | 型号保留 (历史惯例) |
| 11 mm Gras | 11 毫米 格拉斯 | 历史弹药 (1500/1502) |
| 6.5x50mm SR Arisaka | 6.5×50 毫米 SR 有坂 | 日制弹药 (1500/1502) |
| 7x57mm Mauser | 7×57 毫米毛瑟 | 德制弹药 |
| 8x50mm R Lebel | 8×50 毫米 R 勒贝尔 | 法制弹药 |
| Barrel length: 720 mm | 枪管长度:７２０ 毫米 | — |
| Muzzle velocity: 900 m/s | 初速:９００ 米／秒 | — |
| Rate of fire: 450 to 600 | 射速:４５０ 至 ６００ 发／分钟 | — |

### ⚠️ mod 名 / 国家名
| 原文 | AI 采用 | 说明 |
|---|---|---|
| British Empire | 大英帝国 | 标准译名 |
| Boer Republics | 布尔共和国 | 标准译名 |
| Western Front | 西线 | 一战标准译名 |
| Asia | — | — |

### ⚠️ 段落标题与分隔符
| 原文 | AI 采用 |
|---|---|
| ^{Boers}: | {布尔}: |
| ^{Bonuses:} | {加成:} |
| ^{General Specifications:} | {一般参数}: |
| ^{General Characteristics}: | {总体特性}: |
| ^{Total Hit Points @ Regular:} | ^{常规总生命值:} |
| BRITISH EMPIRE MG UNITS (1488 分隔符) | BRITISH EMPIRE MG UNITS (保留英文,因前一个 boer 块未翻译时已用中文) |
| FRENCH MG UNITS (1498 分隔符) | FRENCH MG UNITS (同上) |

### ⚠️ 半角数字保留
| 原文 | AI 采用 | 说明 |
|---|---|---|
| 7.92x57mm | 半角 7.92×57 | 弹药型号标准格式 |
| .303 British | 半角 .303 | 弹药型号标准格式 |
| 1,100 mm / 43.31 in. | 半角数字 | 测量单位标准 |
| 7.5 imperial pints | 半角 7.5 | 测量单位 |
| 4.3 litres | 半角 4.3 | 测量单位 |

## AOI/Civilopedia.txt batch_17_sa_1 (idx 1723-1742)

### ⚠️ 术语翻译
| 原文 | AI 采用 | 原因 | 备选 |
|---|---|---|---|
| Colonial Government | 殖民政府 | 与 GLOSSARY 一致 | — |
| Force Publique | 公共部队 | 直译,法语 Force Publique 字面意思 | 也可保留"Force Publique"原名 |
| Askari | 阿斯卡里兵 | GLOSSARY 既有译法 | — |
| NCO (军士长) | 军士长 | 既有军事译法 | — |
| Katanga | 加丹加 | 历史地名音译 | — |
| Northern Rhodesia | 北罗得西亚 | 历史殖民地译名 | 也可"北罗德西亚" |
| Leopoldville | 利奥波德维尔 | 殖民时期金沙萨旧名 | — |
| Batavia, Indonesia | 巴达维亚(Indonesia 保留) | 殖民时期雅加达旧名 | — |
| Congo Free State | 刚果自由邦 | 历史称谓标准译名 | — |
| Belgian Congo | 比属刚果 | 历史称谓标准译名 | — |
| Transvaal | 德兰士瓦 | 南非布尔人共和国译名 | — |
| Cullinan Diamond | 库里南钻石 | 地名音译 | — |
| Premier Diamond Mining Company | 普里米尔钻石采矿公司 | 公司名音译 | — |
| Asscher Brothers | 阿舍尔兄弟 | 人名音译 | — |
| Chuquicamata | 楚基卡马塔 | 智利矿名音译 | — |
| El Chino mine | 埃尔奇诺矿 | 矿名音译 | 也可"埃尔奇诺" |
| Atacama | 阿塔卡马 | 智利地名音译 | — |
| Chalcopyrite | 黄铜矿 | 矿物术语 | — |

### ⚠️ 国家/殖民地名称
| 原文 | AI 采用 | 说明 |
|---|---|---|
| Commonwealth of Australia | 澳大利亚联邦 | 历史正式国名 |
| Dominion of New Zealand | 新西兰自治领 | 历史正式国名 |
| New South Wales | 新南威尔士 | 标准殖民地译名 |
| Tasmania | 塔斯马尼亚 | 标准译名 |
| Australian Capital Territory | 澳大利亚首都领地 | 现代行政区名 |
| Colony of New Zealand | 新西兰殖民地 | 历史称谓 |
| Dominion Day | 自治领日 | 历史节日 |

### ⚠️ 数字/单位处理
- 大段描述文字中数字全部转全角 (例:`530.2 克拉`、`106.04 克`、`3,106.75 克拉`)
- 弹药型号保留半角 (例:`11 mm Albini Rifles` → `11 毫米阿尔比尼步枪`)
- 时间保留半角 (例:`1915-17 年`、`1907 年 9 月 26 日`)
- 货币单位保留半角 (例:`621.35 克`)

### ⚠️ 多义词
| 原文 | 上下文 | AI 采用 | 备选 |
|---|---|---|---|
| settlers | (新南威尔士罪犯殖民地) | 罪犯殖民地 | 也可"罪犯居留地" |
| askaris | (公共部队) | 阿斯卡里兵 | 也可"阿斯卡里" |
| poste | (Force Publique 驻防点) | 驻地 | 也可"哨所" |
| Groupes (brigades) | (FP 集群) | 机动集群(旅) | 加注以说明原文意 |
| mail or post | (邮政) | 邮件 | — |
| Cabinets and state-rooms | (邮轮舱室) | 特等舱 | 也可"特等客舱" |

### ⚠️ 帝国时代/殖民色彩词汇
| 原文 | AI 采用 | 说明 |
|---|---|---|
| terror regime | 恐怖统治 | 历史公认译法(刚果自由邦) |
| slave labour | 奴工 | 历史文献译法 |
| subjugate | 镇压 | 殖民题材用词 |
| civilizing the natives | 教化本地人 | 殖民题材标准译法 |
| eradicating native languages | 根除本地语言 | — |
| middle class (殖民地) | 中产阶级 | 历史术语 |
