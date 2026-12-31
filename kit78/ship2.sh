#!/bin/bash
# ship2.sh "msg" : ขึ้นเว็บจาก worktree แยก (main commit แล้ว)
M="$1"; S=$(git -C /home/claude/ac-mdcu rev-parse HEAD)
while pgrep -f "kit78/ship.sh" >/dev/null; do sleep 5; done
cd /home/claude/shipwt && git checkout -qf --detach $S && git clean -fdq docs && bash kit78/ship.sh ${2:-si_data_obgyn} "$M"
