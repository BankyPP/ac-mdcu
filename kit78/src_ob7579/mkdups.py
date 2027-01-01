import json,glob,os
def load(pref):
  G=[]
  for f in sorted(glob.glob('/tmp/dups/*.json')):
    b=os.path.basename(f)
    if (b[0]=='7')==pref:G+=json.load(open(f))
  return G
def uni(G):
  o=[]
  for g in G:
    g=list(dict.fromkeys(g));h=[x for x in o if set(x)&set(g)];o=[x for x in o if x not in h]
    m=[]
    for x in h+[g]:m+=[k for k in x if k not in m]
    o.append(m)
  return o
C,D,B5,D5='MDCU79|RoC|','MDCU79|RoD|','MDCU75|RoB|','MDCU75|RoD|'
X=[[C+'ANC 6'],[C+'GTD 1','MDCU78|RoB|9'],[C+'อื่น ๆ 1',C+'Puberty 1'],[D+'Puberty 1',D+'Gyn Amenorrhea 1'],[D+'อื่น ๆ 1',D+'Gyn Anatomy 1'],[B5+'8',B5+'25'],[D5+'12',B5+'37'],[D5+'13',B5+'7'],[D5+'11',D+'Infection 6'],[C+'Fetal surveillance 1',B5+'41'],[D5+'19',D5+'31'],[D5+'23',C+'Anemia & thalassemia 2'],[D5+'28',C+'Gyn Dysmenorrhea 1'],[B5+'40',D+'Fetal surveillance 3'],[C+'Gyn Ovarian neoplasm 1',C+'Gyn อื่น ๆ 2']]
m=uni(load(True)+X)
try:Y=json.load(open('/tmp/dups_st_extra.json'))
except Exception:Y=[]
s=uni(load(False)+Y)
json.dump(dict(mcq=m,st=s),open('/home/claude/ac-mdcu/parts/dups_ob7579.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
  for g in m+s:
    if len(g)>1:print(' ‖ '.join(g).replace('MDCU',''))
  print(len(m),len(s),max(map(len,m)))
