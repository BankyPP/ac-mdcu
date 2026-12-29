#!/bin/bash
# bash kit78/go.sh <dump> <slug> <ชุด_NN> '<prefix>|'  → รวมชิ้น /tmp/p/<ชุด_NN>_*.txt + /tmp/p/ov_<ชุด_NN>.json (fin.py) แล้วรันด่านความยาว+ตัวหนา (runl.sh)
# ตัวอย่าง Gyne SI: bash kit78/go.sh /home/claude/si.json si_data_obgyn SI134_403a 'SI134|Ro403|'
cd "$(dirname "$0")/.."; python3 kit78/fin.py "$3" "$4" && bash kit78/runl.sh "$1" "$2" "$3" 2>&1 | tail -60 | cut -c1-240
