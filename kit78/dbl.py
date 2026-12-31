import sys,re;sys.path.insert(0,'/home/claude/ac-mdcu/kit78')
from dq import load
D=load();H=re.compile('<[^>]+>')
for k,v in D.items():
  for f,x in v.items():
    L=list(x.values()) if isinstance(x,dict) else [x] if isinstance(x,str) else [y for y in x if isinstance(y,str)]
    for t in L:
      m=re.search(r'(.{8,}?)\s*(?:·\s*)?\1',H.sub('',t))
      if m:print(k,f,m.group(0)[:100])
