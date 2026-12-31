# chk.sh <set> <prefix> <gen.py>
cd /home/claude/ac-mdcu; [ -n "$3" ] && python3 -W ignore $3
bash kit78/go.sh /home/claude/si.json si_data_obgyn $1 "$2" | grep -E "ต้อง|OK|MISS|สั้น"
echo "-- dup"; python3 kit78/dupadd.py /home/claude/si.json $1|tail -30
echo "-- num"; python3 kit78/numadd.py /home/claude/si.json $1|tail -40
echo "-- vdup"; python3 kit78/vdup.py /home/claude/si.json $1|tail -15
echo "-- dbl"; python3 kit78/dbl.py|grep "${2%%|*}|" | tail -5
