#!/usr/bin/env bash
# 翻译工作流入口
#
# 用法:
#   ./wrap.sh translate <mod>/<file> <block_idx>  # 译 + 校验 + commit(主代理手动调用)
#   ./wrap.sh linebreak <mod>/<file> <block_idx>   # 分行 + 校验 + commit
#   ./wrap.sh validate <mod>/<file> [--phase=...]
#   ./wrap.sh checkpoint <mod>/<file>              # refresher + consistency_check
#   ./wrap.sh status                                # git log --oneline | tail -20

set -e

cd "$(dirname "$0")/.."
ROOT=$(pwd)

cmd=${1:-}
shift || true

case "$cmd" in
  translate)
    file=$1; block_idx=$2
    echo "[translate] file=$file block=$block_idx"
    python3 tools/extract_blocks.py "$file" tmp/blocks --at "$block_idx" --output tmp/blocks/block_$(printf '%04d' "$block_idx").txt
    echo "[translate] 抽取完成。等待子代理翻译 tmp/blocks/block_$(printf '%04d' "$block_idx").txt"
    echo "[translate] 译完后跑: ./wrap.sh commit-translate '$file' $block_idx"
    ;;
  commit-translate)
    file=$1; block_idx=$2
    python3 tools/reassemble.py "$file" tmp/blocks
    python3 tools/validate.py "$file" --phase=translate
    echo "[commit] Phase 1 通过。运行 git add + commit"
    git add "$file"
    msg=$(git diff --cached --name-only | head -1 | xargs -I {} basename {} .txt)
    git commit -m "${file}: #block_${block_idx} (lines ~)"
    echo "[done] Phase 1 commit 完成"
    ;;
  linebreak)
    file=$1; block_idx=$2
    echo "[linebreak] file=$file block=$block_idx"
    python3 tools/extract_blocks.py "$file" tmp/blocks --at "$block_idx" --output tmp/blocks/block_$(printf '%04d' "$block_idx").txt
    python3 tools/apply_linebreak.py tmp/blocks/block_$(printf '%04d' "$block_idx").txt --in-place
    python3 tools/reassemble.py "$file" tmp/blocks
    python3 tools/validate.py "$file" --phase=linebreak
    git add "$file"
    git commit -m "perf(${file}): linebreak #block_${block_idx}"
    echo "[done] Phase 2 commit 完成"
    ;;
  validate)
    file=$1; shift || true
    python3 tools/validate.py "$file" "$@"
    ;;
  checkpoint)
    file=$1
    echo "[checkpoint] file=$file"
    bash tools/refresher.sh "$file"
    python3 tools/consistency_check.py "$file"
    ;;
  status)
    git log --oneline -20
    ;;
  *)
    echo "Usage: $0 {translate|commit-translate|linebreak|validate|checkpoint|status} ..."
    exit 1
    ;;
esac