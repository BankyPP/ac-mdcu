#!/bin/bash
# bash parts/r04/ship.sh "ข้อความ"  — ตรวจ → commit ต้นฉบับ → ดึงของแชทอื่น → build MDCU + SI → push (ห้าม --force)
set -eo pipefail; cd "$(dirname "$0")/../.."; M=$1
TR=$'\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>'
python3 parts/r04/build.py; node --check site/app.js; node --check site/meq.js; node --check site/osce.js
git add parts data_subspe site tools README.md img config.json; git diff --cached --quiet || git commit -qm "$M$TR"
for i in 1 2 3 4; do
  git checkout -q -- docs; git clean -fdq docs
  [ "$(git rev-parse --is-shallow-repository)" = true ] && git fetch -q --deepen=50 origin main || git fetch -q origin main
  git rebase -q origin/main || { git rebase --abort; echo "ชนกัน — หยุด"; exit 1; }
  python3 build_site.py | tail -1; python3 build_site.py --inst si | tail -1
  git add docs; git diff --cached --quiet || git commit -qm "$M (build)$TR"
  if git push -q origin HEAD:main; then echo "PUSHED $(git rev-parse --short HEAD)"; grep -o 'const BUILD="[^"]*"' docs/index.html docs/si/index.html; exit 0; fi
  git reset -q HEAD~1; sleep $((i*7))
done; exit 1
