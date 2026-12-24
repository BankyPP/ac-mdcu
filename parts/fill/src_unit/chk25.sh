#!/bin/bash
# usage: chk.sh NN  (runs src, uchk, lenchk, bitchk)
cd /home/claude/ac-mdcu
N=$1
{ cat parts/fill/src_unit/h25.py /tmp/w/b$N.py; echo; echo "save(Q,'parts/fill/l25_r$N.json')"; } > parts/fill/src_unit/L25_r$N.py
python3 parts/fill/src_unit/L25_r$N.py || exit 1
python3 parts/fill/src_unit/uchk.py L25 parts/fill/l25_r$N.json | tail -15
python3 parts/fill/src_unit/lenchk.py parts/fill/l25_r$N.json | tail -15
python3 parts/fill/src_unit/bitchk.py parts/fill/l25_r$N.json | tail -15
