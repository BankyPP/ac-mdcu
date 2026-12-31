#!/bin/bash
# shipit.sh <src prefix e.g. a> <set PED77A> "msg"
cd /home/claude/ac-mdcu
python3 tools/explain_build.py data_ped 2>&1 | tail -3
git add -A kit78 parts data_ped && git commit -qm "$1"
git fetch -q origin main && git rebase -q origin/main 2>&1 | tail -2
git log --oneline | head -1
