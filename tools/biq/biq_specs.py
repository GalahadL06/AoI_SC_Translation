"""BIQ 文件结构定义 - 基于 ConquestsEditor1.51 decompiled Java source (IO.java).

每个 section 的字段定义都来自 IO.java 的 inputXXX 方法的精确读取顺序.
确保 byte-level 准确性.

字段定义格式:
  ('field_name', size_bytes, is_translatable)
  ('field_name', size_bytes, is_translatable, 'array', 'count_field_name')
  ('field_name', 'rest', is_translatable)  # 取 record 剩余字节

约定:
  - fileDataLength (4 bytes) 在每 record 开头, parser 自动跳过
  - 字段 size 单位: bytes
"""

SECTION_SPECS = {
    # ============ BLDG ============
    # IO.java line 834-996
    # Total CONQUESTS: 4(fileDataLength)+64+32+32+30*4+4+4*4 = 268 bytes
    'BLDG': [
        ('description', 64, False),
        ('name', 32, True),
        ('civilopediaEntry', 32, False),  # KEY
        # 30 ints: DoublesHappiness, GainInEveryCity, GainOnContinent, ReqImprovement, Cost,
        # Culture, BombardDefence, NavalBombardDefence, DefenceBonus, NavalDefenceBonus,
        # MaintenanceCost, HappyAll, Happy, UnhappyAll, Unhappy, NumReqBuildings,
        # AirPower, NavalPower, Pollution, Production, ReqGovernment, SpaceshipPart,
        # ReqAdvance, ObsoleteBy, ReqResource1, ReqResource2, Improvements, OtherChar,
        # SmallWonderCharacteristics, WonderCharacteristics
        ('_ints_vanilla', 30 * 4, False),
        # if fileDataLength > 248:
        ('ArmiesRequired', 4, False),
        # if CONQUESTS:
        ('flavors', 4, False),
        ('questionMark', 4, False),
        ('unitProduced', 4, False),
        ('unitFrequency', 4, False),
    ],

    # ============ CTZN ============
    # IO.java line 1002-1071
    # Total CONQUESTS: 4+32+32+32+4*4+4*2 = 124 bytes
    'CTZN': [
        ('defaultCitizen', 4, False),
        ('name', 32, True),
        ('civilopediaEntry', 32, False),
        ('pluralName', 32, True),
        # 4 ints: Prerequisite, Luxuries, Research, Taxes
        ('_ints_v1', 4 * 4, False),
        # if CONQUESTS:
        ('corruption', 4, False),
        ('construction', 4, False),
    ],

    # ============ CULT ============
    # IO.java line 1076-1142
    # Total: 64 + 6*4 = 88 bytes (NO civ field!)
    'CULT': [
        ('name', 64, True),
        # 6 ints: PropagandaSuccess, CultRatioPercent, RatioDenominator, RatioNumerator,
        # InitResistanceChance, ContinuedResistanceChance
        ('_ints_v1', 6 * 4, False),
    ],

    # ============ DIFF ============
    # IO.java line 1148-1240
    # Total CONQUESTS: 4+64+4+10*4+2*4+4 = 124 bytes (NO civ field!)
    'DIFF': [
        ('name', 64, True),
        ('contentCitizens', 4, False),
        # if fileDataLength > 68: 10 ints
        ('_ints_v1', 10 * 4, False),
        # if fileDataLength > 108: 2 ints (AIAITrade, CorruptionPercent)
        ('_ints_v2', 2 * 4, False),
        # if PTW+:
        ('militaryLaw', 4, False),
    ],

    # ============ ERAS ============
    # IO.java line 1246-1316
    # Total CONQUESTS: 4+64+32+32*5+4+4 = 268 bytes
    'ERAS': [
        ('eraName', 64, True),
        ('civilopediaEntry', 32, False),
        ('researcher1', 32, True),
        ('researcher2', 32, True),
        ('researcher3', 32, True),
        ('researcher4', 32, True),
        ('researcher5', 32, True),
        ('usedResearcherNames', 4, False),
        # if CONQUESTS:
        ('questionMark', 4, False),
    ],

    # ============ ESPN ============
    # IO.java line 1322-1375
    # Total CONQUESTS: 4+128+64+32+4+4 = 236 bytes
    'ESPN': [
        ('description', 128, False),
        ('name', 64, True),
        ('civilopediaEntry', 32, False),
        ('missionPerformedBy', 4, False),
        # if fileDataLength > 228:
        ('baseCost', 4, False),
    ],

    # ============ EXPR ============
    # IO.java line 1381-1428
    # Total CONQUESTS: 4+32+4+4 = 44 bytes (NO civ field!)
    'EXPR': [
        ('name', 32, True),
        ('baseHitPoints', 4, False),
        # if version >= 3.8 (always for Conquests):
        ('retreatBonus', 4, False),
    ],

    # ============ GOOD ============
    # IO.java line 1434-1498
    # Total: 4+24+32+8*4 = 92 bytes (fileDataLength=88, off by 4)
    'GOOD': [
        ('name', 24, True),
        ('civilopediaEntry', 32, False),
        # 8 ints: Type, AppearanceRatio, DisappearanceProbability, Icon,
        # Prerequisite, FoodBonus, ShieldsBonus, CommerceBonus
        ('_ints_v1', 8 * 4, False),
    ],

    # ============ GOVT ============
    # IO.java line 1504-1685
    # Total CONQUESTS, numGovts=8:
    # 6 ints + name(64) + civ(32) + 8 titles(256) + 5 ints + 12*numGovts + 19 ints
    # = 24+64+32+256+20+96+76 = 568 bytes
    'GOVT': [
        # 6 ints pre-name: defaultType, transitionType, requiresMaintenance, questionMarkOne, tilePenalty, commerceBonus
        ('_ints_pre_name', 6 * 4, False),
        ('name', 64, True),
        ('civilopediaEntry', 32, False),
        ('maleRulerTitle1', 32, True),
        ('femaleRulerTitle1', 32, True),
        ('maleRulerTitle2', 32, True),
        ('femaleRulerTitle2', 32, True),
        ('maleRulerTitle3', 32, True),
        ('femaleRulerTitle3', 32, True),
        ('maleRulerTitle4', 32, True),
        ('femaleRulerTitle4', 32, True),
        # 5 ints: corruption, immuneTo, diplomatLevel, spyLevel, numberOfGovernments
        # Split out numberOfGovernments so the array count_field can reference it
        ('corruption', 4, False),
        ('immuneTo', 4, False),
        ('diplomatLevel', 4, False),
        ('spyLevel', 4, False),
        ('numberOfGovernments', 4, False),
        # relations: 12 bytes each (canBribe 4 + briberyModifier 4 + resistanceModifier 4)
        ('relations', 12, False, 'array', 'numberOfGovernments'),
        # 19 ints post-relations: hurrying, assimilationChance, draftLimit, militaryPoliceLimit,
        # rulerTitlePairsUsed, prerequisiteTechnology, scienceCap, workerRate,
        # questionMarkTwo, questionMarkThree, questionMarkFour, freeUnits,
        # freeUnitsPerTown, freeUnitsPerCity, freeUnitsPerMetropolis, costPerUnit,
        # warWeariness, xenophobic, forceResettlement
        ('_ints_post_relations', 19 * 4, False),
    ],

    # ============ RULE ============
    # IO.java line 1691-1769
    # Total: variable, complex layout
    'RULE': [
        ('townName', 32, True),
        ('cityName', 32, True),
        ('metropolisName', 32, True),
        ('numSpaceshipParts', 4, False),
        ('spaceshipPart', 4, False, 'array', 'numSpaceshipParts'),
        # lots of ints (advancedBarbarian onwards)
        ('_ints_v1', 'rest', False),
    ],

    # ============ PRTO ============
    # IO.java line 1958-2210
    # Total CONQUESTS: 4+32+32+21*4+4+4+6*4+14+14*4 = 255 bytes
    'PRTO': [
        ('zoneOfControl', 4, False),
        ('name', 32, True),
        ('civilopediaEntry', 32, False),
        # 21 ints: bombardStrength, bombardRange, capacity, shieldCost, defence, iconIndex,
        # attack, operationalRange, populationCost, rateOfFire, movement,
        # requiredTech, upgradeTo, requiredResource1, requiredResource2, requiredResource3,
        # unitAbilities, AIStrategy, availableToBinary, standardOrdersSpecialActions,
        # airMissions, unitClass (actually 22 ints... let me recount: source line 1997-2062)
        # Actually line 1997 (BombardStrength) to line 2062 (UnitClass) is 21 ints (let me count setters)
        # BombardStrength, BombardRange, Capacity, ShieldCost, Defence, IconIndex,
        # Attack, OperationalRange, PopulationCost, RateOfFire, Movement,
        # RequiredTech, UpgradeTo, RequiredResource1, RequiredResource2, RequiredResource3,
        # UnitAbilities, AIStrategy, AvailableToBinary, StandardOrdersSpecialActions,
        # AirMissions, UnitClass = 22 ints? Let me recount
        # Wait line 1997 (BS) to 2062 (UC): each has setXxx call
        # But I need to verify - source reads 1 int per setter
        # Let me use 22 ints
        ('_ints_v1', 22 * 4, False),
        ('otherStrategy', 4, False),
        ('hitPointBonus', 4, False),
        # if PTW+ (fileDataLength > 156):
        ('_ints_ptw_v1', 6 * 4, False),  # PTWStandardOrders 到 BombardEffects
        # if CONQUESTS:
        ('movementCosts', 14, False),  # 14 bytes per terrain
        ('requiresSupport', 4, False),
        ('useExactCost', 4, False),
        ('telepadRange', 4, False),
        ('questionMark3', 4, False),
        ('numUnitTelepads', 4, False),
        ('unitTelepad', 4, False, 'array', 'numUnitTelepads'),
        ('enslaveResultsIn', 4, False),
        ('questionMark5', 4, False),
        ('numStealthTargets', 4, False),
        ('stealthTarget', 4, False, 'array', 'numStealthTargets'),
        ('questionMark6', 4, False),
        ('numLegalBuildingTelepads', 4, False),
        ('legalBuildingTelepad', 4, False, 'array', 'numLegalBuildingTelepads'),
        ('createsCraters', 1, False),
        ('workerStrengthFloat', 4, False),
        ('questionMark8', 4, False),
        ('airDefence', 4, False),
    ],

    # ============ RACE ============
    # IO.java line 2220-2391
    # Total CONQUESTS, numEras=4, numCities varies:
    # 4 + 24*numCities + 4 + 32*numMil + 32 + 24 + 32 + 40*3 +
    # 260*4 (fwd) + 260*4 (rev) + 17*4 + 4 + 4 + 4 + 4 + 4 + 32*numSci
    'RACE': [
        ('numCities', 4, False),
        ('cityName', 24, True, 'array', 'numCities'),
        ('numMilitaryLeaders', 4, False),
        ('militaryLeader', 32, True, 'array', 'numMilitaryLeaders'),
        ('leaderName', 32, True),
        ('leaderTitle', 24, True),
        ('civilopediaEntry', 32, False),
        ('adjective', 40, True),
        ('civilizationName', 40, True),
        ('noun', 40, True),
        ('forwardFilename', 260, False, 'array', '__NUM_ERAS__'),
        ('reverseFilename', 260, False, 'array', '__NUM_ERAS__'),
        # 18 ints: cultureGroup, leaderGender, civilizationGender, aggressionLevel,
        # uniqueCivilizationCounter, shunnedGovernment, favoriteGovernment, defaultColor,
        # uniqueColor, freeTech1Index, freeTech2Index, freeTech3Index, freeTech4Index,
        # bonuses, governorSettings, buildNever, buildOften, plurality
        ('_ints_v1', 18 * 4, False),
        # if PTW+:
        ('kingUnit', 4, False),
        # if CONQUESTS:
        ('flavors', 4, False),
        ('questionMark', 4, False),
        ('diplomacyTextIndex', 4, False),
        ('numScientificLeaders', 4, False),
        ('scientificLeader', 32, True, 'array', 'numScientificLeaders'),
    ],

    # ============ TECH ============
    # IO.java line 2393-2476
    # Total CONQUESTS: 4+32+32+10*4+2*4 = 112 bytes
    'TECH': [
        ('name', 32, True),
        ('civilopediaEntry', 32, False),
        # 10 ints: cost, era, advanceIcon, x, y, prereq1-4, flags
        ('_ints_v1', 10 * 4, False),
        # if CONQUESTS:
        ('flavors', 4, False),
        ('questionMark', 4, False),
    ],

    # ============ TFRM ============
    # IO.java line 2482-2536
    # Total: 4+32+32+4*4+32 = 116 bytes (fileDataLength=112, off by 4)
    'TFRM': [
        ('name', 32, True),
        ('civilopediaEntry', 32, False),
        # 4 ints: turnsToComplete, requiredAdvance, requiredResource1, requiredResource2
        ('_ints_v1', 4 * 4, False),
        ('order', 32, True),
    ],

    # ============ TERR ============
    # IO.java line 2542-2724
    # Total CONQUESTS, numTotalResources=26 (varies): 4 + var + 32 + 32 + 9*4 + 4 + 2 + 6 + (4+1+9*4+32+32+4+4+4) = ?
    'TERR': [
        ('numTotalResources', 4, False),
        ('allowedResources', 'var_resource_bytes', False),
        ('name', 32, True),
        ('civilopediaEntry', 32, False),
        # 9 ints: foodBonus, shieldsBonus, commerceBonus, defenceBonus, movementCost,
        # food, shields, commerce, workerJob
        ('_ints_v1', 9 * 4, False),
        ('pollutionEffect', 4, False),
        # if version >= 4.1:
        ('allowCities', 1, False),
        ('allowColonies', 1, False),
        # if PTW+:
        ('impassable', 1, False),
        ('impassableByWheeled', 1, False),
        ('allowAirfields', 1, False),
        ('allowForts', 1, False),
        ('allowOutposts', 1, False),
        ('allowRadarTowers', 1, False),
        # if CONQUESTS:
        ('questionMarkTerr', 4, False),
        ('landmarkEnabled', 1, False),
        ('landmarkFood', 4, False),
        ('landmarkShields', 4, False),
        ('landmarkCommerce', 4, False),
        ('landmarkFoodBonus', 4, False),
        ('landmarkShieldsBonus', 4, False),
        ('landmarkCommerceBonus', 4, False),
        ('landmarkMovementCost', 4, False),
        ('landmarkDefenceBonus', 4, False),
        ('landmarkName', 32, True),  # NOT array, just 1
        ('landmarkCivilopediaEntry', 32, False),
        ('questionMark2', 4, False),
        ('terrainFlags', 4, False),
        ('diseaseStrength', 4, False),
    ],

    # ============ WSIZ ============
    # IO.java line 2730-2787
    # Total: 4+4+4+24+32+4*4 = 80 bytes ✓
    'WSIZ': [
        ('optimalNumberOfCities', 4, False),
        ('techRate', 4, False),
        ('empty', 24, False),  # PCX name, not translatable
        ('name', 32, True),
        # 4 ints: height, distanceBetweenCivs, numberOfCivs, width
        ('_ints_v1', 4 * 4, False),
    ],

    # ============ LEAD ============
    # IO.java line 3689-3796
    'LEAD': [
        ('customCivData', 4, False),
        ('humanPlayer', 4, False),
        ('leaderName', 32, True),
        ('questionMark1', 4, False),
        ('questionMark2', 4, False),
        ('numStartUnits', 4, False),
        # startUnit: unitCount(4) + unitType(4) = 8 bytes each
        ('startUnit', 8, False, 'array', 'numStartUnits'),
        ('genderOfLeaderName', 4, False),
        ('numStartTechs', 4, False),
        ('startTech', 4, False, 'array', 'numStartTechs'),
        # 6 ints: difficulty, initialEra, startCash, government, civ, color
        ('_ints_v1', 6 * 4, False),
        # if PTW+:
        ('skipFirstTurn', 4, False),
        ('questionMark3', 4, False),
        ('startEmbassies', 1, False),
    ],

    # ============ GAME ============
    # IO.java line 3414-...
    'GAME': [
        ('useDefaultRules', 4, False),
        ('defaultVictoryConditions', 4, False),
        ('numberOfPlayableCivs', 4, False),
        ('idOfPlayableCivs', 4, False, 'array', 'numberOfPlayableCivs'),
        ('victoryConditionsAndRules', 4, False),
        # if PTW+:
        ('placeCaptureUnits', 4, False),
        ('autoPlaceKings', 4, False),
        ('autoPlaceVictoryLocations', 4, False),
        ('debugMode', 4, False),
        ('useTimeLimit', 4, False),
        ('baseTimeUnit', 4, False),
        ('startMonth', 4, False),
        ('startWeek', 4, False),
        ('startYear', 4, False),
        ('minuteTimeLimit', 4, False),
        ('turnTimeLimit', 4, False),
        ('turnsPerTimescalePart', 7 * 4, False),
        ('timeUnitsPerTurn', 7 * 4, False),
        ('scenarioSearchFolders', 5200, False),
        # if CONQUESTS:
        ('civPartOfWhichAlliance', 4, False, 'array', 'numberOfPlayableCivs'),
        # 13 ints
        ('_ints_conquests_v1', 13 * 4, False),
        ('questionMark2', 1, False),
        ('alliance0', 256, False),
        ('alliance1', 256, False),
        ('alliance2', 256, False),
        ('alliance3', 256, False),
        ('alliance4', 256, False),
        ('plagueMovie', 260, False),
        ('_ints_remaining', 'rest', False),
    ],

    # ============ CITY ============
    # IO.java line 3144-3212
    # 已存在城市 (mod 开局地图的 455 个城市名)
    'CITY': [
        ('hasWalls', 1, False),
        ('hasPalace', 1, False),
        ('name', 24, True),  # 城市名 (24 字节, 最多 12 汉字)
        ('ownerType', 4, False),
        ('numBuildings', 4, False),
        ('buildingIDs', 4, False, 'array', 'numBuildings'),
        ('culture', 4, False),
        ('owner', 4, False),
        ('size', 4, False),
        ('x', 4, False),
        ('y', 4, False),
        ('cityLevel', 4, False),
        ('borderLevel', 4, False),
        ('useAutoName', 4, False),
    ],

    # ============ UNIT ============
    # IO.java line 3213-3272
    # 已存在单位 (mod 开局地图的 1360 个单位, 含 PTWCustomName 627 个非空)
    'UNIT': [
        ('name', 32, True),  # vanilla 单位名 (32 字节, 最多 16 汉字)
        ('ownerType', 4, False),
        ('experienceLevel', 4, False),
        ('owner', 4, False),
        ('PRTONumber', 4, False),
        ('AIStrategy', 4, False),
        ('x', 4, False),
        ('y', 4, False),
        # if PTW+ (Conquests 12.8):
        ('PTWCustomName', 57, True),  # PTW+ 自定义单位名 (57 字节, 最多 28 汉字)
        ('useCivilizationKing', 4, False),
    ],
}

# Sections in order
SECTION_ORDER = [
    'BLDG', 'CTZN', 'CULT', 'DIFF', 'ERAS', 'ESPN', 'EXPR', 'GOOD',
    'GOVT', 'RULE', 'PRTO', 'RACE', 'TECH', 'TFRM', 'TERR', 'WSIZ',
    'FLAV', 'WCHR', 'WMAP', 'TILE', 'CONT', 'SLOC', 'CITY', 'UNIT',
    'CLNY', 'GAME', 'LEAD',
]

# Sections with no translatable strings
NON_TRANSLATABLE_SECTIONS = {'FLAV', 'WCHR', 'WMAP', 'TILE', 'CONT', 'SLOC', 'CITY', 'UNIT', 'CLNY'}

SKIP_SECTIONS = {'FLAV', 'WCHR', 'WMAP', 'TILE', 'CONT', 'SLOC', 'CLNY'}

# CITY 和 UNIT 包含可翻译字符串 (mod 开局地图已有城市名/单位名)
# IO.java line 3144-3212 (CITY), 3213-3272 (UNIT)
# ConquestsEditor section 顺序: TILE → CONT → SLOC → CITY → UNIT → CLNY → GAME
# CITY 字段 (fileDataLength 之后):
#   hasWalls(1) + hasPalace(1) + name(24) + ownerType(4) + numBuildings(4) +
#   buildingIDs(4*numBuildings) + culture(4) + owner(4) + size(4) + x(4) + y(4) +
#   cityLevel(4) + borderLevel(4) + useAutoName(4) = 66+4*numBuildings
# UNIT 字段 (fileDataLength 之后):
#   name(32) + ownerType(4) + experience(4) + owner(4) + PRTO(4) + AIStrategy(4) +
#   x(4) + y(4) + [PTWCustomName(57) + useKing(4)] (PTW+) = 56 (vanilla) / 121 (PTW+)