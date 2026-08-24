#!/usr/bin/env bash
# 重读规则 + 术语 + 最近 diff。防漂移检查点。

set -e

cd "$(dirname "$0")/.."

file=${1:-}

echo "========================================"
echo "  REFRESHER · $(date '+%Y-%m-%d %H:%M:%S')"
echo "========================================"
echo
echo "## AGENTS.md 关键规则摘要"
echo
grep -E '^\*\*|^### |^## [0-9]+\.' AGENTS.md | head -40
echo
echo "## GLOSSARY.md 摘要(单位类)"
grep -E '^\| [A-Z]' GLOSSARY.md 2>/dev/null | head -20
echo
echo "## 最近 10 个 commit"
git log --oneline -10
echo
if [ -n "$file" ] && [ -f "$file" ]; then
  echo "## $file 最近 diff 统计"
  git diff --stat HEAD~5 HEAD -- "$file" 2>/dev/null || echo "(无足够历史)"
fi
echo
echo "========================================"
echo "  现在可以继续翻译工作。"
echo "========================================"