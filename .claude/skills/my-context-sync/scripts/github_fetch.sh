#!/usr/bin/env bash
# github_fetch.sh — gh CLI로 GitHub 활동 수집
# 사용법: bash github_fetch.sh [days]

DAYS=${1:-7}
SINCE=$(date -d "-${DAYS} days" +"%Y-%m-%dT%H:%M:%SZ" 2>/dev/null || date -v "-${DAYS}d" +"%Y-%m-%dT%H:%M:%SZ")

echo "## GitHub"
echo ""
echo "> 수집 기간: 최근 ${DAYS}일 | 수집 시각: $(date +"%Y-%m-%d %H:%M")"
echo ""

echo "### 오픈 PR"
PR_LIST=$(gh pr list --author "@me" --state open --json number,title,repository,updatedAt --limit 10 2>/dev/null)
PR_COUNT=$(echo "$PR_LIST" | python3 -c "import sys,json; d=json.load(sys.stdin); print(len(d))" 2>/dev/null || echo "0")

if [ "$PR_COUNT" = "0" ]; then
  echo "> 오픈 PR 없음"
else
  echo "$PR_LIST" | python3 -c "
import sys, json
data = json.load(sys.stdin)
for pr in data:
    print(f'- PR #{pr[\"number\"]}: {pr[\"title\"]} ({pr[\"repository\"][\"name\"]})')
"
fi

echo ""
echo "### 최근 커밋"
gh search commits --author "@me" --sort committer-date --limit 7 2>/dev/null | \
  awk -F'\t' '{print "- ["$1"]", $3, "("$5")"}' | head -7

echo ""
echo "### 할당된 이슈"
ISSUE_LIST=$(gh issue list --assignee "@me" --state open --limit 5 2>/dev/null)
if [ -z "$ISSUE_LIST" ]; then
  echo "> 할당된 이슈 없음"
else
  echo "$ISSUE_LIST" | awk '{print "- Issue #"$1": "$3}'
fi
