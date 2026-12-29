#!/bin/bash
# bash kit78/boldfix/ship.sh <DIR เช่น data_subspe หรือ si/data_med> <dump.json> "ข้อความ commit" <spec.txt …>
set -eo pipefail; cd "$(dirname "$0")/../.."; D=$1; DUMP=$2; M=$3; shift 3; SL=${D//\//_}
python3 kit78/boldfix/bf.py chk "$DUMP" "$@" | grep -v '  ?' | tail -3
git fetch -q origin main; git -c rebase.autoStash=true rebase -q origin/main || { echo "ชนกัน — หยุด"; exit 1; }
python3 kit78/boldfix/bf.py apply "$DUMP" "$SL" "$@"
python3 tools/explain_build.py "$SL" >/tmp/bf1.txt 2>&1 || true   # สร้าง explain.js ก่อน แล้วคงความยาวเดิม
grep -A8 '❌ gate\|❌ key' /tmp/bf1.txt && exit 1 || true
node kit78/boldfix/keep.js "$D"
python3 tools/explain_build.py "$SL" >/tmp/bf2.txt 2>&1 || { tail -8 /tmp/bf2.txt; exit 1; }
node kit78/dump.js "$D" /tmp/bf_after.json >/dev/null
python3 - "$DUMP" /tmp/bf_after.json <<'P'
import json,re,sys,html
a,b=(json.load(open(x)) for x in sys.argv[1:3]);S=lambda x:html.unescape(re.sub('</?(b|strong)>','',json.dumps(x,ensure_ascii=False)))
bad=[k for k in a if S(a[k])!=S(b.get(k))]
print('เปลี่ยนตัวหนา',sum(a[k]!=b.get(k) for k in a),'ข้อ · เนื้อหาเปลี่ยน',len(bad),bad[:5]);sys.exit(1 if bad else 0)
P
I=; case $D in si/*) I="--inst si";; esac   # วอร์ดของเว็บ SI ต้อง build ด้วย --inst si
python3 build_site.py $I >/tmp/bf3.txt 2>&1 || { tail -8 /tmp/bf3.txt; exit 1; }
git add kit78/boldfix "parts/explain/$SL" "$D/explain.js" tools/style_old_29dec.bin docs; git commit -qm "$M"
git push -q origin HEAD:main && echo "PUSHED $(git rev-parse --short HEAD)"; grep -oh 'const BUILD="[^"]*"' docs/index.html docs/si/index.html 2>/dev/null
