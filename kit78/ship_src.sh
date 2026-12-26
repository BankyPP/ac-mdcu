#!/bin/bash
# bash kit78/ship_src.sh "ข้อความ" <ไฟล์/โฟลเดอร์ต้นฉบับ …>  — ขึ้นเว็บเมื่อหลายแชททำพร้อมกัน: commit ต้นฉบับ → rebase → build ใหม่ → push (ชนกัน = วนใหม่เอง ห้าม --force)
set -eo pipefail; cd "$(dirname "$0")/.."; M=$1; shift
git add -- "$@"; git diff --cached --quiet || git commit -qm "$M"
for i in 1 2 3 4 5; do
  git checkout -q -- .; git clean -fdq docs; git fetch -q origin main
  git rebase -q -X theirs origin/main || { git rebase --abort; echo "ชนกันที่ไฟล์ต้นฉบับ — หยุด"; exit 1; }
  python3 tools/station_explain_build.py; python3 build_site.py | tail -1
  if git diff --quiet HEAD -- si site tools build_site.py 2>/dev/null && [ -z "$SI" ]; then :; else python3 build_site.py --inst si | tail -1; fi
  git add -A; git commit -qm "$M (build)" || true
  if git push -q origin HEAD:main; then echo "PUSHED $(git rev-parse --short HEAD)"; grep -o 'const BUILD="[^"]*"' docs/index.html docs/si/index.html; exit 0; fi
  git reset -q --hard HEAD~1; sleep $((i*5))
done; echo "push ไม่ผ่าน"; exit 1
