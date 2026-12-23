#!/bin/bash
# bash kit78/chk.sh <dump.json> <แพตช์…>  → gate + bold + ความยาวที่ขาด
cd "$(dirname "$0")/.."; python3 kit78/gate78.py "$@"; shift; python3 kit78/bold.py "$@"
