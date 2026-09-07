# AOI(Age of Imperialism)汉化仓库

源 mod 路径:`<项目根>/AOI/`
参考汉化:`<项目根>/文明3汉化补丁/`

## 简介

殖民主义题材 mod,1895-1924 年时代背景,包含大量一战前/一战时期军事单位与科技。

## 文件清单

```
AoI/
├── text/                   ← 翻译后 .txt 产物(GB2312)
│   ├── Civilopedia.txt     ← 2525 个 #块
│   ├── labels.txt
│   ├── labels - NORAZE.txt
│   ├── labels - steam version.txt
│   ├── script.txt
│   ├── diplomacy.txt
│   ├── Tutorial.txt
│   ├── PediaIcons.txt      ← 原样复制(引擎依赖)
│   └── Music.txt           ← 原样复制(MP3 列表)
├── AOI_V5.6.biq            ← AOI_MOD 译后(GBK 编码,CRLF)
├── AOI_V5.1.biq            ← AoI5.0_fixOnly 译后
└── AOI_V4.0.biq            ← AoI5.0 译后
```

## 翻译工作流

1. 查阅 `GLOSSARY.md`(强制)
2. 每 `#块` 走子代理翻译 + `validate.py --phase=translate` + commit
3. 每 `#块` 跑 `apply_linebreak.py` + `validate.py --phase=linebreak` + commit
4. 每 50 块触发 `refresher.sh` + `consistency_check.py` + 用户抽查

详见 `AGENTS.md`。

## 工具入口

```bash
./tools/wrap.sh translate AoI/text/Civilopedia.txt 100
./tools/wrap.sh linebreak AoI/text/Civilopedia.txt 100
./tools/wrap.sh validate AoI/text/Civilopedia.txt --phase=translate
./tools/wrap.sh checkpoint AoI/text/Civilopedia.txt
```