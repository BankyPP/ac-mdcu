import json,re,glob,sys
for f in sorted(glob.glob('/home/claude/ac-mdcu/parts/explain/data_ped/zzL_%s*.json'%sys.argv[1])):
  for k,q in json.load(open(f)).items():
    t=json.dumps(q,ensure_ascii=False)
    for m in re.finditer(r'(ด้วย|ไว้|แล้ว|ทันที|ก่อน|เสมอ|ทุกครั้ง|ได้|นาน|มาก|เร็ว|ไหม|ใหม่|อยู่|จริง)\s?\1(?!ยวก)',t): print(k,t[max(0,m.start()-25):m.end()+10])
