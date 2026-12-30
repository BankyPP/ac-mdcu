# python3 kit78/readst.py <slug> <key ย่อย|@ลำดับ> …  → อ่านกล่องสรุปข้อฉบับรวมจากแพตช์ (สุ่มอ่านก่อนขึ้นเว็บ) · @ลำดับใช้ลำดับจาก $ST (dump_st)
import json,glob,sys,os,re
P={};K=list(json.load(open(os.environ.get('ST','/home/claude/st.json'))))
for p in glob.glob(f'parts/station_explain/{sys.argv[1]}/*.json'):P.update(json.load(open(p)))
for a in sys.argv[2:]:
  k=K[int(a[1:])] if a[0]=='@' else a;e=P[k];print('\n##',a,k)
  for f in ('interp','why','wrong','trap','summary','opinion','mnemonic','variants'):print(f+':',*(e[f] if isinstance(e[f],list) else [re.sub('<[^>]+>','*',e[f])]),sep='\n - ' if isinstance(e[f],list) else ' ')
