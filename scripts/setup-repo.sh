#!/usr/bin/env bash
# Give a repository the shared labels and Discussions. Safe to run again.
#   scripts/setup-repo.sh orbit saturn
set -euo pipefail
org=aphelionhq

rename() { # old new: keeps the label on existing issues
  grep -qx "$1" <<<"$labels" && ! grep -qx "$2" <<<"$labels" && gh label edit "$1" -R "$repo" --name "$2" >/dev/null || true
}

for name in "${@:?usage: scripts/setup-repo.sh <repo>...}"; do
  repo=$org/$name
  labels=$(gh label list -R "$repo" -L 200 --json name --jq '.[].name')
  rename documentation docs
  rename enhancement feature-request
  rename "help wanted" accepting-prs
  while IFS='|' read -r label color description; do
    gh label create "$label" -R "$repo" --color "$color" --description "$description" --force
  done <<'LABELS'
bug|F44250|Something is broken
docs|B9F5AD|The documentation is wrong or missing
feature-request|84B6EB|A new idea. Moves to a proposal in Discussions
support|FCB8FA|A question about use. Moves to Q&A in Discussions
no-reproduction|000000|We cannot repeat the bug. Closes the issue
needs-response|D83BD2|We wait for the author. Closes after 10 days
accepting-prs|3DEFE9|Agreed, and free to take
good first issue|7057FF|Small, and a good start
awaiting release|F6BF51|Fixed on develop, not released yet
roadmap|A9682F|Planned work
dependencies|0366D6|Updates a dependency
LABELS
  gh repo edit "$repo" --enable-discussions --enable-issues
  echo "$repo: ready"
done
