#!/usr/bin/env bash
# 開いている Dependabot の PR のうち、条件をすべて満たすものをマージする。
#   - 作者が Dependabot で、コミットは Dependabot の署名付きの1件だけ（人が手を加えた PR は対象外）
#   - すべての更新が minor / patch
#   - 変更が package.json と package-lock.json だけ
#   - ci（check・e2e）と codeql（analyze）を含む、すべての検査が成功
# 条件を満たさない PR には何もしない。
#
# 使い方: REPO=所有者/名前 bash scripts/dependabot-automerge.sh
#   DRY_RUN=1    判定だけしてマージしない
#   PRS="12 6"   対象の PR を指定（DRY_RUN のときだけ。閉じた PR でも判定できる）
set -euo pipefail
: "${REPO:?}"
BASE=${BASE:-main}
DRY_RUN=${DRY_RUN:-}
REQUIRED='["check","e2e","analyze"]'
api() { gh api "$@"; }

if [ -n "$DRY_RUN" ] && [ -n "${PRS:-}" ]; then
  numbers=$PRS
else
  numbers=$(api "repos/$REPO/pulls?state=open&base=$BASE&per_page=100" \
    --jq '.[] | select(.user.login == "dependabot[bot]") | .number')
fi

# 対象外なら理由を出力する。対象なら何も出力しない
reason() {
  local n=$1 sha=$2 pr=$3 commits files checks
  jq -e --arg repo "$REPO" '.user.login == "dependabot[bot]" and .head.repo.full_name == $repo and (.draft | not)' \
    <<<"$pr" >/dev/null || { echo "Dependabot の PR ではない、または下書き"; return; }

  commits=$(api "repos/$REPO/pulls/$n/commits?per_page=100")
  jq -e --arg sha "$sha" 'length == 1 and .[0].sha == $sha and .[0].author.login == "dependabot[bot]" and .[0].commit.verification.verified' \
    <<<"$commits" >/dev/null || { echo "Dependabot の署名付きコミット1件だけではない"; return; }

  # コミットメッセージの updated-dependencies に、更新ごとの種類が書かれている
  jq -e '.[0].commit.message
    | [scan("(?m)^- dependency-name: ")] as $names
    | [scan("(?m)^  update-type: (\\S+)") | .[0]] as $types
    | ($names | length) > 0 and ($names | length) == ($types | length)
      and all($types[]; . == "version-update:semver-minor" or . == "version-update:semver-patch")' \
    <<<"$commits" >/dev/null || { echo "minor / patch 以外の更新を含む（人が確認する）"; return; }

  files=$(api "repos/$REPO/pulls/$n/files?per_page=100")
  jq -e 'length > 0 and length < 100 and all(.[]; .status == "modified" and (.filename | test("^((web|infra)/)?package\\.json$|^package-lock\\.json$")))' \
    <<<"$files" >/dev/null || { echo "package.json / package-lock.json 以外の変更を含む"; return; }

  checks=$(api "repos/$REPO/commits/$sha/check-runs?per_page=100")
  jq -e --argjson required "$REQUIRED" '.total_count <= 100
      and all(.check_runs[]; .status == "completed" and (.conclusion | IN("success", "neutral", "skipped")))
      and ($required - [.check_runs[] | select(.conclusion == "success") | .name]) == []' \
    <<<"$checks" >/dev/null || { echo "検査が終わっていない、または失敗している"; return; }
}

merged=0
for n in $numbers; do
  pr=$(api "repos/$REPO/pulls/$n")
  sha=$(jq -r .head.sha <<<"$pr")
  why=$(reason "$n" "$sha" "$pr")
  if [ -n "$why" ]; then
    echo "#$n 対象外: $why"
  elif [ -n "$DRY_RUN" ]; then
    echo "#$n 対象（DRY_RUN のためマージしない）"
  # sha を渡すので、判定のあとに PR が変わっていればマージされない
  elif api -X PUT "repos/$REPO/pulls/$n/merge" -f merge_method=merge -f "sha=$sha" >/dev/null; then
    echo "#$n マージした"
    merged=1
  else
    echo "::warning::#$n マージできなかった（競合なら Dependabot が作り直したあとに再判定する）"
  fi
done

# GITHUB_TOKEN でのマージは main の ci を起動しないので、明示的に動かす
if [ "$merged" = 1 ]; then
  api -X POST "repos/$REPO/actions/workflows/ci.yml/dispatches" -f "ref=$BASE"
fi
