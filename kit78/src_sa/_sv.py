# from _sv import *; Q(key, interp=…, trap=…, summary=[…], opinion=…, mnemonic=…, variants=[…]); S(key+'#1', exp=…); save('patch_sa_NN')
import json,os
P={}
def Q(k,**f):assert k not in P,k;P[k]=f
def S(k,**f):assert k not in P,k;P[k]=f
def save(n):
  p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../parts/meqaudit',n+'.json');json.dump(P,open(p,'w'),ensure_ascii=False,indent=1);print(n,len(P))
