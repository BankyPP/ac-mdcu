import sys,json,re,subprocess
print(subprocess.run(['python3','kit78/gate78.py','/tmp/all_gy.json',*sys.argv[1:]],capture_output=True,text=True).stdout.strip())
T=lambda s:len(re.sub('<[^>]+>','',s if isinstance(s,str) else ' '.join(s)).replace('&lt;','<').replace('&gt;','>'))
C=dict(interp=200,why=600,trap=230,summary=950,opinion=260,variants=420);n=0
for p in sys.argv[1:]:
  for k,v in json.load(open(p)).items():
    for f,c in C.items():
      if T(v.get(f,''))>c: n+=1;print(k,f,T(v[f]),'>',c)
    for a,t in v.get('wrong',{}).items():
      if T(t)>230: n+=1;print(k,'wrong',a,T(t),'>230')
    if re.search('16th ed',json.dumps(v)): n+=1;print(k,'16th ed')
print('CEIL',n)
