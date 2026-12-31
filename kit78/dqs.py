# ย่อ: ไม่โชว์ข้อ need {}
import subprocess,sys,re
o=subprocess.run(['python3','/home/claude/ac-mdcu/kit78/dq.py',sys.argv[1]],capture_output=True,text=True).stdout
for b in re.split(r'\n(?=## )',o):
  if 'need {}' in b and 'src:' not in b and '| src' in b:
    m=re.search(r'\nans (.*) \| src (.*)',b)
    if m and m[1][2:40]==m[2][:38]:
      print(re.match('## (\S+ ?\S*) ←',b)[1] if re.match('## (\S+ ?\S*) ←',b) else b[:30],'ok');continue
  print(b)
