import re,json,os
R='/home/claude/ac-mdcu/parts/explain/'
def fx(v):
  if isinstance(v,str): return re.sub(r'<(?!/?b>)','&lt;',v)
  if isinstance(v,(list,tuple)): return [fx(x) for x in v]
  return {k:fx(x) for k,x in v.items()}
def save(P,d,name): json.dump({k:fx(v) for k,v in P.items()},open(R+d+'/'+name+'.json','w'),ensure_ascii=False,indent=1)
def mkap(P,K):   # ap(ข้อ,'summary',ลำดับ,'ข้อความต่อท้าย')
  def ap(n,f,i,t):
    if isinstance(P[K(n)][f],str): P[K(n)][f]+=t
    else: P[K(n)][f][i]+=t
  return ap
