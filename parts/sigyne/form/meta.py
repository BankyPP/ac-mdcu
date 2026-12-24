import json
B={'A':'1.1 2.1 3.1 3.2 3.3 3.4 4.1 4.2 4.3','B':'4.4 4.5 4.6 4.7 4.8 4.9 4.10 4.11 4.12 12.5 12.6','C':'5.1 5.2 5.3 6.1 7.1 7.2 7.3 7.4 7.5 402.6','D':'8.1 8.2 8.3 402.7 11.1 12.1 12.2 12.3 12.4 402.5','E':'9.1 9.2 9.3 9.4 9.5 9.6 9.7 402.2','F':'9.8 9.9 9.10 9.11 10.1 10.2 402.1 10.3 10.4','G':'10.5 10.6 10.7 10.8 10.9 12.7 12.8 12.9 12.10 402.4 402.8'}
NS={'1.1':4,'3.1':1,'3.2':3,'3.3':1,'5.2':3,'6.1':3,'8.3':3,'9.1':4,'9.3':3,'9.7':1,'10.1':3,'10.3':3,'10.7':3}
X={'10.3':[('3b','จงบอกชื่อยาที่ใช้รักษาโรคนี้ (แบบที่ถามในไฟล์แยก 404)')],'5.2':[('1b','จงให้การวินิจฉัย (แบบที่ถามในไฟล์แยก 404)')],'3.3':[('1b','จงระบุ pattern of bleeding ของแถว E, D และ B (รอบ 413–414 ถามเฉพาะ 3 แถวนี้)')]}
IMG={'8.1':['gfq_8-1a','gfq_8-1b'],'12.7':['gfq_12-7a','gfq_12-7b']}
ALT={'9.1':['gfq_404-2'],'4.2':['gfq_408-4'],'12.3':['gfq_404-5'],'7.3':['gfq_408-6'],'10.1':['gfq_408-1'],'9.3':['gfq_408-2'],'10.7':['gfq_408-3'],'7.1':['gfq_403-4'],'8.1':['gfq_408-7'],'12.7':['gfq_408-8'],'4.7':['gfq_408-9'],'9.9':['gfq_408-10']}
from sep import SEP
M={}
for b,s in B.items():
    for i in s.split():
        f=i.startswith('402.');m={'batch':b,'img':[f"gfq_{i.replace('.','-')}"] if i not in IMG else IMG[i],'kimg':f"gk134_form402_{i[4:]}" if f else f"gk134_formall_{i.replace('.','-')}",'subs':[str(k+1) for k in range(NS.get(i,2))]}
        if i in X:m['subs']+=[a for a,_ in X[i]];m['extra']=dict(X[i])
        if i in ALT:m['alt']=ALT[i]
        k=[f"{e['ro']} {n}: {e['raw']}" for e in SEP for n in [e['orig']] if e['m']==i and not f]
        if k:m['keys_in_separate_files']=k
        M[i]=m
if __name__=='__main__':
    json.dump(M,open('parts/sigyne/form/meta.json','w'),ensure_ascii=False,indent=1);print(len(M),sum(len(m['subs']) for m in M.values()))
