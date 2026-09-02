# Civ3 BIQ 汉化翻译标准

> 来源: 文明3汉化补丁 conquests.biq 汉化对照. 277 个翻译条目.

## 翻译原则 (从汉化补丁推断)

1. **civ (内部 ID) 不译**: 例如 `BLDG_Palace`, `PRTO_Spearman`.
2. **name 字段翻译**: 32 字节 fixed-length, 最大 16 汉字 (GBK 2 字节/字).
3. **description / eraName 字段也可译**: 64 字节.
4. **专有名词保留**: 人名 (Shakespeare, Magellan), 地名 (Forbidden Palace).
5. **缩写/型号保留**: SAM Missile, ICBM.

## 字段宽度限制 (GBK)

| 字段 | 字节 | 最大汉字 | 备注 |
|------|------|----------|------|
| name (BLDG/PRTO/TECH/GOVT/TERR/TFRM/GOOD/LEAD/CTZN) | 32 | 16 | 显示名 |
| description (BLDG) | 64 | 32 | 长描述 |
| eraName (ERAS) | 64 | 32 | 时代名 |
| name (DIFF) | 64 | 32 | 难度名 |
| civilizationName (RACE) | 40 | 20 | 文明名 |
| adjective (RACE) | 40 | 20 | 形容词 |
| noun (RACE) | 40 | 20 | 名词 |
| leaderName (RACE) | 32 | 16 | 领袖名 |
| leaderTitle (RACE) | 24 | 12 | 头衔 |

## 翻译对照表 (BLDG/PRTO/TECH/GOVT/TERR/TFRM/GOOD/LEAD/ERAS)

| Civ (内部 ID) | Section | EN | ZH |
|---------------|---------|----|----|
| `BLDG_Airport` | BLDG | Airport | **航空港** |
| `BLDG_Apollo_Project` | BLDG | Apollo Program | **阿波罗计划** |
| `BLDG_Aqueduct` | BLDG | Aqueduct | **引水渠** |
| `BLDG_Art_of_War` | BLDG | Sun Tzu's Art of War | **孙子兵法** |
| `BLDG_Artemis` | BLDG | The Temple of Artemis | **阿耳特弥斯神庙** |
| `BLDG_Bank` | BLDG | Bank | **银行** |
| `BLDG_Barracks` | BLDG | Barracks | **兵营** |
| `BLDG_Battlefield_Medicine` | BLDG | Battlefield Medicine | **战地医疗** |
| `BLDG_Cathedral` | BLDG | Cathedral | **教堂** |
| `BLDG_Circumnavig` | BLDG | Magellan's Voyage | **麦哲伦的远航** |
| `BLDG_Civil_Defense` | BLDG | Civil Defense | **人防设施** |
| `BLDG_Coal_Plant` | BLDG | Coal Plant | **火电站** |
| `BLDG_Coastal_Fortress` | BLDG | Coastal Fortress | **海防炮台** |
| `BLDG_Colosseum` | BLDG | Colosseum | **竞技场** |
| `BLDG_Colossus` | BLDG | The Colossus | **巨人像** |
| `BLDG_Commercial_Dock` | BLDG | Commercial Dock | **商业码头** |
| `BLDG_Courthouse` | BLDG | Courthouse | **法院** |
| `BLDG_Cure_for_Cancer` | BLDG | Cure for Cancer | **治疗癌症** |
| `BLDG_Epic` | BLDG | Heroic Epic | **英雄史诗** |
| `BLDG_Factory` | BLDG | Factory | **工厂** |
| `BLDG_Forbidden_Palace` | BLDG | Forbidden Palace | **紫禁城** |
| `BLDG_Granary` | BLDG | Granary | **粮仓** |
| `BLDG_Gre` | BLDG | Shakespeare's Theater | **莎士比亚剧场** |
| `BLDG_Great_Ironworks` | BLDG | Iron Works | **大铁厂** |
| `BLDG_Great_Library` | BLDG | The Great Library | **大图书馆** |
| `BLDG_Great_Wall` | BLDG | The Great Wall | **长城** |
| `BLDG_Hanging_Gardens` | BLDG | The Hanging Gardens | **空中花园** |
| `BLDG_Harbor` | BLDG | Harbor | **海港** |
| `BLDG_Hospital` | BLDG | Hospital | **医院** |
| `BLDG_Hydro_Plant` | BLDG | Hydro Plant | **水电站** |
| `BLDG_Intelligence_Center` | BLDG | Intelligence Agency | **情报局** |
| `BLDG_Internet` | BLDG | The Internet | **因特网** |
| `BLDG_Knights_Templar` | BLDG | Knights Templar | **圣殿骑士团** |
| `BLDG_Lab` | BLDG | Research Lab | **研究实验室** |
| `BLDG_Library` | BLDG | Library | **图书馆** |
| `BLDG_Lighthouse` | BLDG | The Great Lighthouse | **灯塔** |
| `BLDG_Longevity` | BLDG | Longevity | **长寿** |
| `BLDG_Manufacturing_Plant` | BLDG | Manufacturing Plant | **制造中心** |
| `BLDG_Marketplace` | BLDG | Marketplace | **市场** |
| `BLDG_Mass_Transit_System` | BLDG | Mass Transit System | **公交系统** |
| `BLDG_Mausoleum` | BLDG | The Mausoleum of Mausollos | **摩索拉斯陵墓** |
| `BLDG_Military_Academy` | BLDG | Military Academy | **西点军校** |
| `BLDG_Nuclear_Plant` | BLDG | Nuclear Plant | **核电站** |
| `BLDG_Offshore_Platform` | BLDG | Offshore Platform | **钻井平台** |
| `BLDG_Oracle` | BLDG | The Oracle | **神谕** |
| `BLDG_Palace` | BLDG | Palace | **宫殿** |
| `BLDG_Pentagon` | BLDG | The Pentagon | **五角大楼** |
| `BLDG_Police_Station` | BLDG | Police Station | **警察局** |
| `BLDG_Pyramids` | BLDG | The Pyramids | **金字塔** |
| `BLDG_Recycling_Center` | BLDG | Recycling Center | **循环利用中心** |
| `BLDG_SAM_Missile_Battery` | BLDG | SAM Missile Battery | **防空导弹基地** |
| `BLDG_SDI` | BLDG | Strategic Missile Defense | **战略导弹防御计划** |
| `BLDG_SETI_Program` | BLDG | SETI program | **探索外星人计划** |
| `BLDG_SS_Cockpit` | BLDG | SS Cockpit | **驾驶舱** |
| `BLDG_SS_Engine` | BLDG | SS Engine | **发动机** |
| `BLDG_SS_Exterior_Casing` | BLDG | SS Exterior Casing | **保护外套** |
| `BLDG_SS_Fuel_Cells` | BLDG | SS Fuel Cells | **燃料舱** |
| `BLDG_SS_Landing_Docking_Bay` | BLDG | SS Docking Bay | **接泊舱** |
| `BLDG_SS_Life_Support_System` | BLDG | SS Life Support System | **维生系统** |
| `BLDG_SS_Planetary_Party_Lounge` | BLDG | SS Planetary Party Lounge | **休息舱** |
| `BLDG_SS_Stasis_Chamber` | BLDG | SS Stasis Chamber | **休眠舱** |
| `BLDG_SS_Storage_Supply` | BLDG | SS Storage/Supply | **储藏补给舱** |
| `BLDG_SS_Thrusters` | BLDG | SS Thrusters | **推进器** |
| `BLDG_Sistine_Chapel` | BLDG | Sistine Chapel | **西斯廷教堂** |
| `BLDG_Solar_Plant` | BLDG | Solar Plant | **太阳能发电站** |
| `BLDG_Solar_S` | BLDG | Copernicus' Observatory | **哥白尼天文台** |
| `BLDG_Stock_Exchange` | BLDG | Stock Exchange | **证券交易所** |
| `BLDG_Temple` | BLDG | Temple | **寺庙** |
| `BLDG_University` | BLDG | University | **大学** |
| `BLDG_Wall_Street` | BLDG | Wall Street | **华尔街** |
| `BLDG_Walls` | BLDG | Walls | **城墙** |
| `BLDG_Wealth` | BLDG | Wealth | **财富** |
| `BLDG_Zeus` | BLDG | The Statue of Zeus | **宙斯神像** |
| `ERAS_Ancient_Times` | ERAS | Ancient Times | **古代** |
| `GOVT_Anarchy` | GOVT | Anarchy | **无政府状态** |
| `GOVT_Communism` | GOVT | Communism | **共产主义政体** |
| `GOVT_Democracy` | GOVT | Democracy | **民主政体** |
| `GOVT_Despotism` | GOVT | Despotism | **专制政体** |
| `GOVT_Fascism` | GOVT | Fascism | **法西斯政体** |
| `GOVT_Feudalism` | GOVT | Feudalism | **封建政体** |
| `GOVT_Monarchy` | GOVT | Monarchy | **君主政体** |
| `GOVT_Republic` | GOVT | Republic | **共和政体** |
| `PRTO_Abu` | PRTO | Abu | **艾卜伯克尔** |
| `PRTO_Alexander` | PRTO | Alexander | **亚历山大** |
| `PRTO_Ancient_Cavalry` | PRTO | Ancient Cavalry | **远古骑兵** |
| `PRTO_Archer` | PRTO | Archer | **弓箭手** |
| `PRTO_Army` | PRTO | Army | **军团** |
| `PRTO_Artillery` | PRTO | Artillery | **野战炮** |
| `PRTO_Bismarck` | PRTO | Bismarck | **俾斯麦** |
| `PRTO_Bomber` | PRTO | Bomber | **轰炸机** |
| `PRTO_Bowman` | PRTO | Bowman | **巴比伦射手** |
| `PRTO_Brennus` | PRTO | Brennus | **布雷努斯** |
| `PRTO_Caesar` | PRTO | Caesar | **凯撒** |
| `PRTO_Cannon` | PRTO | Cannon | **加农炮** |
| `PRTO_Caravel` | PRTO | Caravel | **快帆船** |
| `PRTO_Carrack` | PRTO | Carrack | **葡萄牙大帆船** |
| `PRTO_Carrier` | PRTO | Carrier | **航空母舰** |
| `PRTO_Catapult` | PRTO | Catapult | **投石车** |
| `PRTO_Catherine` | PRTO | Catherine | **叶卡捷琳娜** |
| `PRTO_Cavalry` | PRTO | Cavalry | **火枪骑兵** |
| `PRTO_Chariot` | PRTO | Chariot | **战车** |
| `PRTO_Chasquis_Scout` | PRTO | Chasqui Scout | **印加侦察兵** |
| `PRTO_Cleopatra` | PRTO | Cleopatra | **克列奥帕特拉** |
| `PRTO_Cossack` | PRTO | Cossack | **哥萨克骑兵** |
| `PRTO_Cruise_Missile` | PRTO | Cruise Missile | **巡航导弹** |
| `PRTO_Cruiser` | PRTO | Cruiser | **巡洋舰** |
| `PRTO_Crusader` | PRTO | Crusader | **十字军战士** |
| `PRTO_Curragh` | PRTO | Curragh | **小帆船** |
| `PRTO_Dromon` | PRTO | Dromon | **拜占庭纵火船** |
| `PRTO_Elizabeth` | PRTO | Elizabeth | **伊利莎白** |
| `PRTO_Enkidu_Warrior` | PRTO | Enkidu Warrior | **苏美尔武士** |
| `PRTO_Explorer` | PRTO | Explorer | **探险家** |
| `PRTO_F` | PRTO | F-15 | **F-15战斗机** |
| `PRTO_Fighter` | PRTO | Fighter | **战斗机** |
| `PRTO_Flak` | PRTO | Flak | **高射炮** |
| `PRTO_Frigate` | PRTO | Frigate | **三桅战舰** |
| `PRTO_Galleon` | PRTO | Galleon | **大帆船** |
| `PRTO_Galley` | PRTO | Galley | **桡桨船** |
| `PRTO_Gandhi` | PRTO | Gandhi | **甘地** |
| `PRTO_Gilgamesh` | PRTO | Gilgamesh | **吉尔伽美什** |
| `PRTO_Guerilla` | PRTO | Guerilla | **游击队** |
| `PRTO_Hammurabi` | PRTO | Hammurabi | **汉谟拉比** |
| `PRTO_Hannibal` | PRTO | Hannibal | **汉尼拔** |
| `PRTO_Helicopter` | PRTO | Helicopter | **直升机** |
| `PRTO_Henry` | PRTO | Henry | **亨利** |
| `PRTO_Hiawatha` | PRTO | Hiawatha | **海华沙** |
| `PRTO_Hoplite` | PRTO | Hoplite | **希腊重装步兵** |
| `PRTO_Horseman` | PRTO | Horseman | **骑手** |
| `PRTO_Hwacha` | PRTO | Hwach'a | **霹雳炮** |
| `PRTO_ICBM` | PRTO | ICBM | **洲际导弹** |
| `PRTO_Immortals` | PRTO | Immortals | **波斯禁卫军** |
| `PRTO_Impi` | PRTO | Impi | **班图武士** |
| `PRTO_Infa` | PRTO | Infantry | **步兵** |
| `PRTO_Infantry` | PRTO | Infantry | **步兵** |
| `PRTO_Ironclad` | PRTO | Ironclad | **铁甲舰** |
| `PRTO_Isabella` | PRTO | Isabella | **伊莎贝拉** |
| `PRTO_Jaguar_Warrior` | PRTO | Jaguar Warrior | **美洲虎武士** |
| `PRTO_Javelin_Thrower` | PRTO | Javelin Thrower | **玛雅掷矛兵** |
| `PRTO_Jet_Fighter` | PRTO | Jet Fighter | **喷气战斗机** |
| `PRTO_Joan` | PRTO | Joan d'Arc | **贞德** |
| `PRTO_Knight` | PRTO | Knight | **骑士** |
| `PRTO_Leader` | PRTO | Leader | **领袖** |
| `PRTO_Legionary` | PRTO | Legionary | **罗马军团战士** |
| `PRTO_Libyan_Mercenary` | PRTO | Numidian Mercenary | **努米底亚雇佣军** |
| `PRTO_Lincoln` | PRTO | Lincoln | **林肯** |
| `PRTO_Longbowman` | PRTO | Longbowman | **长弓手** |
| `PRTO_Man` | PRTO | Man-O-War | **英国战舰** |
| `PRTO_Mao` | PRTO | Mao | **毛泽东** |
| `PRTO_Marine` | PRTO | Marine | **海军陆战队** |
| `PRTO_Mech_Infantry` | PRTO | Mech Infantry | **机械化步兵** |
| `PRTO_Medieval_Infantry` | PRTO | Medieval Infantry | **中世纪步兵** |
| `PRTO_Mobile_SAM` | PRTO | Mobile SAM | **自行防空导弹** |
| `PRTO_Modern_Armor` | PRTO | Modern Armor | **主战坦克** |
| `PRTO_Montezuma` | PRTO | Montezuma | **孟特祖玛** |
| `PRTO_Mounted_Warrior` | PRTO | Mounted Warrior | **易洛魁马兵** |
| `PRTO_Mursilis` | PRTO | Mursilis | **墨西里斯** |
| `PRTO_Musketeer` | PRTO | Musketeer | **法国火枪手** |
| `PRTO_Musketman` | PRTO | Musketman | **火枪手** |
| `PRTO_NUKE` | PRTO | Tactical Nuke | **战术核导弹** |
| `PRTO_Osman` | PRTO | Osman | **奥斯曼** |
| `PRTO_Pachacuti` | PRTO | Pachacuti | **帕查库提** |
| `PRTO_Panzer` | PRTO | Panzer | **德国坦克** |
| `PRTO_Paratrooper` | PRTO | Modern Paratrooper | **空降兵** |
| `PRTO_Pikeman` | PRTO | Pikeman | **长枪兵** |
| `PRTO_Princess` | PRTO | Princess | **公主** |
| `PRTO_Radar_Artillery` | PRTO | Radar Artillery | **自行火炮** |
| `PRTO_Ragnar` | PRTO | Ragnar | **拉格纳** |
| `PRTO_Rider` | PRTO | Rider | **中国铁骑** |
| `PRTO_Rifleman` | PRTO | Rifleman | **步枪手** |
| `PRTO_Samurai` | PRTO | Samurai | **日本武士** |
| `PRTO_Scout` | PRTO | Scout | **侦察员** |
| `PRTO_Settler` | PRTO | Settler | **移民** |
| `PRTO_Shaka` | PRTO | Shaka | **沙卡** |
| `PRTO_Smoke` | PRTO | Smoke-Jaguar | **黑豹** |
| `PRTO_Spearman` | PRTO | Spearman | **长矛兵** |
| `PRTO_Stealth_Bomber` | PRTO | Stealth Bomber | **隐形轰炸机** |
| `PRTO_Stealth_Fighter` | PRTO | Stealth Fighter | **隐形战斗机** |
| `PRTO_Submarine` | PRTO | Submarine | **潜艇** |
| `PRTO_Swiss_Mercenary` | PRTO | Swiss Mercenary | **瑞士雇佣军** |
| `PRTO_Swordsman` | PRTO | Swordsman | **剑士** |
| `PRTO_TOW_Infantry` | PRTO | TOW Infantry | **反坦克步兵** |
| `PRTO_Tank` | PRTO | Tank | **坦克** |
| `PRTO_Temujin` | PRTO | Temujin | **铁木真** |
| `PRTO_Theodora` | PRTO | Theodora | **提奥多拉** |
| `PRTO_Three_Man_Chariot` | PRTO | Three-Man Chariot | **赫梯战车** |
| `PRTO_Tokugawa` | PRTO | Tokugawa | **德川** |
| `PRTO_Transport` | PRTO | Transport | **运输船** |
| `PRTO_Trebuchet` | PRTO | Trebuchet | **抛石机** |
| `PRTO_WWII_Paratrooper` | PRTO | Paratrooper | **伞兵** |
| `PRTO_Wang` | PRTO | Wang Kon | **王建** |
| `PRTO_War_Chariot` | PRTO | War Chariot | **埃及战车** |
| `PRTO_War_Elephant` | PRTO | War Elephant | **印度战象** |
| `PRTO_Warrior` | PRTO | Warrior | **武士** |
| `PRTO_William_of_Orange` | PRTO | William of Orange | **威廉** |
| `PRTO_Worker` | PRTO | Worker | **工人** |
| `PRTO_Xerxes` | PRTO | Xerxes | **薛西斯** |
| `TECH_Advanced_Flight` | TECH | Advanced Flight | **航空** |
| `TECH_Alphabet` | TECH | Alphabet | **字母** |
| `TECH_Amphibious_Warfare` | TECH | Amphibious War | **两栖作战** |
| `TECH_Astronomy` | TECH | Astronomy | **天文学** |
| `TECH_Banking` | TECH | Banking | **银行** |
| `TECH_Bronze_Working` | TECH | Bronze Working | **青铜器** |
| `TECH_Ceremonial_Burial` | TECH | Ceremonial Burial | **葬礼** |
| `TECH_Chemistry` | TECH | Chemistry | **化学** |
| `TECH_Code_of_Laws` | TECH | Code of Laws | **法律** |
| `TECH_Com` | TECH | Communism | **共产主义** |
| `TECH_Combustion` | TECH | Combustion | **内燃机** |
| `TECH_Computers` | TECH | Computers | **计算机** |
| `TECH_Currenc` | TECH | Currency | **货币** |
| `TECH_Democracy` | TECH | Democracy | **民主制** |
| `TECH_Ecology` | TECH | Ecology | **生态学** |
| `TECH_Economics` | TECH | Economics | **经济学** |
| `TECH_Education` | TECH | Education | **教育** |
| `TECH_Electronics` | TECH | Electronics | **电子学** |
| `TECH_Fission` | TECH | Fission | **核裂变** |
| `TECH_Flight` | TECH | Flight | **飞行** |
| `TECH_Free_Artistry` | TECH | Free Artistry | **艺术** |
| `TECH_Gunpowder` | TECH | Gunpowder | **火药** |
| `TECH_Horseback_Ridin` | TECH | Horseback Riding | **骑术** |
| `TECH_Iron_Working` | TECH | Iron Working | **铁器** |
| `TECH_Literature` | TECH | Literature | **文学** |
| `TECH_Magnetism` | TECH | Magnetism | **磁学** |
| `TECH_Map_Making` | TECH | Map Making | **制图术** |
| `TECH_Masonry` | TECH | Masonry | **石工术** |
| `TECH_Mass_Production` | TECH | Mass Production | **流水线** |
| `TECH_Mathematics` | TECH | Mathematics | **数学** |
| `TECH_Medicin` | TECH | Medicine | **医学** |
| `TECH_Metallurgy` | TECH | Metallurgy | **冶金学** |
| `TECH_Military_Tradition` | TECH | Military Tradition | **军事制度** |
| `TECH_Miniaturization` | TECH | Miniaturization | **小型化** |
| `TECH_Motorized_Transportation` | TECH | Motorized Transportation | **机动车** |
| `TECH_Music_Theory` | TECH | Music Theory | **音乐** |
| `TECH_Mysticism` | TECH | Mysticism | **神秘主义** |
| `TECH_Nationalism` | TECH | Nationalism | **民族主义** |
| `TECH_Navigation` | TECH | Navigation | **导航术** |
| `TECH_Nuclear_Power` | TECH | Nuclear Power | **核能** |
| `TECH_Philosophy` | TECH | Philosophy | **哲学** |
| `TECH_Physics` | TECH | Physics | **物理学** |
| `TECH_Polytheism` | TECH | Polytheism | **多神教** |
| `TECH_Pottery` | TECH | Pottery | **陶器** |
| `TECH_Recycling` | TECH | Recycling | **废物回收** |
| `TECH_Replaceable_Parts` | TECH | Replaceable Parts | **零部件** |
| `TECH_Rocketry` | TECH | Rocketry | **火箭** |
| `TECH_Sat` | TECH | Satellites | **人造卫星** |
| `TECH_Space_Flight` | TECH | Space Flight | **航天** |
| `TECH_Steam_Power` | TECH | Steam Power | **蒸汽机** |
| `TECH_Superconductor` | TECH | Superconductor | **超导体** |
| `TECH_Synthet` | TECH | Synthetic Fibers | **合成纤维** |
| `TECH_The` | TECH | The Republic | **共和制** |
| `TECH_The_Wheel` | TECH | The Wheel | **轮子** |
| `TECH_Theory_of_Gravity` | TECH | Theory of Gravity | **重力论** |
| `TECH_Warrior_Code` | TECH | Warrior Code | **武士道** |
| `TECH_Writing` | TECH | Writing | **书写** |
| `TERR_Desert` | TERR | Desert | **沙漠** |
| `TERR_Flood_Plain` | TERR | Flood Plain | **冲积平原** |
| `TERR_Forest` | TERR | Forest | **森林** |
| `TERR_Grassland` | TERR | Grassland | **草原** |
| `TERR_Hills` | TERR | Hills | **丘陵** |
| `TERR_Jungle` | TERR | Jungle | **丛林** |
| `TERR_Marsh` | TERR | Marsh | **沼泽** |
| `TERR_Mountains` | TERR | Mountains | **山地** |
| `TERR_Plains` | TERR | Plains | **平原** |
| `TERR_Tundra` | TERR | Tundra | **冻土** |
| `TERR_Volcano` | TERR | Volcano | **火山** |
| `TFRM_Airfield` | TFRM | Airfield | **修建机场** |
| `TFRM_Barricades` | TFRM | Barricade | **修建关隘** |
| `TFRM_Clear_Damage` | TFRM | Clear Damage | **清除废墟** |
| `TFRM_Clear_Forest` | TFRM | Clear Forest | **砍伐森林** |
| `TFRM_Clear_Wetlands` | TFRM | Clear Wetlands | **改造湿地** |
| `TFRM_Fortress` | TFRM | Fortress | **修建要塞** |
| `TFRM_Irrigation` | TFRM | Irrigation | **灌溉** |
| `TFRM_Mine` | TFRM | Mine | **开矿** |
| `TFRM_Outpost` | TFRM | Outpost | **修建了望塔** |
| `TFRM_Plant_Forest` | TFRM | Plant Forest | **种植森林** |
| `TFRM_Radar_Tower` | TFRM | Radar Tower | **修建雷达站** |
| `TFRM_Railroad` | TFRM | Railroad | **修建铁路** |
| `TFRM_Road` | TFRM | Road | **修建道路** |
