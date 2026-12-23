#!/bin/bash
# bash kit78/chk.sh <dump.json> <แพตช์…>  → gate + bold + ความยาวที่ขาด
cd "$(dirname "$0")/.."; r=0; python3 kit78/gate78.py "$@" || r=1; shift; python3 kit78/bold.py "$@" || r=1; exit $r
