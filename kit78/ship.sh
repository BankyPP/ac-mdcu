#!/bin/bash
# bash kit78/ship.sh <data_ped|data_obgyn|si_data_obgyn> "ข้อความ commit"   — ขึ้นเว็บแบบปลอดภัยเมื่อมี 2 แชททำพร้อมกัน (Ped / OB-GYN)
# commit เฉพาะต้นฉบับก่อน → ดึงของอีกแชทมาวางต่อ → build ใหม่จากของรวม → push · ถูกปฏิเสธ = ดึงใหม่ build ใหม่เอง (ห้าม push --force)
set -eo pipefail; cd "$(dirname "$0")/.."; D=${1//\//_}; M=$2; W=${D/#si_/si/}; I=; [ "$W" = "$D" ] || I="--inst si"; GEN="docs $W/explain.js"   # si_data_obgyn = วอร์ดของเว็บ SI (build ด้วย --inst si)
python3 kit78/bold.py parts/explain/$D/zq*.json || { echo "ตัวหนา/ความยาวไม่ผ่าน — หยุด ยังไม่ commit"; exit 1; }
python3 tools/explain_build.py $D > /tmp/ship_gate.txt 2>&1 || { grep -A20 "❌" /tmp/ship_gate.txt || tail -20 /tmp/ship_gate.txt; echo "ด่าน DEPTH78 ไม่ผ่าน — หยุด ยังไม่ commit"; exit 1; }
git add parts/explain/$D kit78; git diff --cached --quiet || git commit -qm "$M"
for i in 1 2 3 4 5; do
  git checkout -q -- $GEN; git clean -fdq docs
  git fetch -q origin main; git rebase -q origin/main || { git rebase --abort; echo "ชนกันที่ไฟล์ต้นฉบับ — หยุด ให้ดูเอง"; exit 1; }
  python3 tools/explain_build.py $D | tail -3; python3 build_site.py $I | tail -2
  git add $GEN; git commit -qm "$M (build)"
  if git push -q origin HEAD:main; then echo "PUSHED $(git rev-parse --short HEAD)"; grep -o 'const BUILD="[^"]*"' docs/${I:+si/}index.html; exit 0; fi
  git reset -q HEAD~1; sleep $((i*7))
done; echo "push ไม่ผ่าน 5 รอบ"; exit 1
