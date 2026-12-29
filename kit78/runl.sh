#!/bin/bash
# bash kit78/runl.sh <dump> <slug> <ชุด_NN>   → สร้างแพตช์จาก src_len แล้วรันด่านความยาว+ตัวหนา
set -e; cd "$(dirname "$0")/.."; O=parts/explain/$2/zzL_$3.json
python3 kit78/src_len/$3.py; python3 kit78/addk.py $1 /tmp/add.json $O; python3 kit78/gate78.py $1 $O ${4:-} || true; python3 kit78/bold.py $O
