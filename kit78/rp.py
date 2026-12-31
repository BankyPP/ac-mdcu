def r(f,L):
  s=open(f).read()
  for a,b in L:
    if a not in s:print('MISS',a);continue
    s=s.replace(a,b)
  open(f,'w').write(s)
