# python3 kit78/numfix.py <slug> < แก้.json   [[ชุด เช่น 78B, ข้อความเดิม, ข้อความใหม่]] → แก้ตัวเลขที่ผิดพร้อมกันทั้ง src_len/<ชุด>_*.py และ parts/explain/<slug>/zz[LN]_*<ชุด>*.json (ข้อที่ขึ้นเว็บแล้ว ห้ามรัน runl.sh ซ้ำ)
import json,sys,glob
s=sys.argv[1]
for a,o,n in json.load(sys.stdin):
  for g in (f'kit78/src_len/{a}_*.py',f'parts/explain/{s}/zz[LN]_*.json'):
    c=0
    for f in sorted(glob.glob(g)):
      t=open(f).read()
      if o in t:c+=t.count(o);open(f,'w').write(t.replace(o,n))
    if c!=1:print('⚠ พบ',c,'ที่',g,'|',o[:60])
