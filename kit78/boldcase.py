# เติมตัวหนา interp/approach ของเคส MEQ เดิม (ไม่เปลี่ยนถ้อยคำ) → parts/meqaudit/patch_sa_d0_bold.json
import json,re,sys
d=json.load(open('/tmp/case.json'))
DX=r"""mature cystic teratoma|preeclampsia with severe features|superimposed preeclampsia|severe preeclampsia|late preterm PROM|PPROM ก่อน 34 wk|Dx PPROM|ruptured ectopic pregnancy|ruptured tubal pregnancy|ruptured ectopic|ectopic แตก|ectopic pregnancy|simple hyperplasia without atypia|hyperplasia without atypia|adenomyosis|abruptio placentae|placental abruption with threatened preterm labor|placental abruption|severe abruption|Dx abruption|placenta previa|= abruption|= previa|preeclampsia; DBP ≥ 110|probable chancroid|chancroid|mitral stenosis \(rheumatic heart disease\)|= MS \(RHD\)|hyperemesis gravidarum with dehydration|perimenopause \(late menopausal transition\)|perimenopause|stage −1|SCC cervix|CA cervix \(SCC\)|cervical cancer|hypovolemic shock|cord prolapse|POP \+ cystocele \+ rectocele|POP|complete hydatidiform mole|complete mole|molar pregnancy|torsion ของ theca lutein cyst|ovarian torsion|poorly differentiated endometrioid adenocarcinoma|endometrioid adenocarcinoma|endometrial cancer|endometrial CA|breech presentation|preterm labor|myoma uteri with heavy menstrual bleeding and anemia|myoma uteri|chronic hypertension|PID|TOA|bilateral ovarian cancer|epithelial ovarian cancer|ovarian cancer|incomplete abortion|threatened abortion|septic abortion|imperforate hymen|transverse vaginal septum|MRKH|endometriosis|endometrioma|genital herpes|HSV|syphilis|GDM|PCOS|anovulation|chorioamnionitis|uterine atony|PPH|uterine rupture|uterine perforation|perforation|hyperthyroidism|thyroid storm|sexual assault|outflow obstruction|FGR|dysgerminoma|germ cell tumor|infertility|menopause|stress urinary incontinence|SUI|vaginitis|candidiasis|trichomoniasis|bacterial vaginosis|labor arrest|CPD|shoulder dystocia|eclampsia|HELLP|genital ulcer disease|primary amenorrhea|previa|abruption|hyperemesis|APH|PMB|GTN|torsion|TOA|AUB"""
TX=r"""sterile speculum exam|sterile speculum|expectant|steroid|MgSO<sub>4</sub>|MgSO₄|emergency laparotomy|salpingectomy|salpingostomy|methotrexate|progestin|LNG-IUS|hysterectomy|ARM \+ คลอดทางช่องคลอด|elective C/S 36–37 wk|elective C/S 36 0/7–37 6/7 wk|ห้าม digital PV|ห้าม PV|emergency C/S|C/S|resuscitate|azithromycin 1 g PO ×1|echo|vaginal delivery|thiamine|antiemetic เป็นขั้น|estrogen \+ progestogen|E\+P เพราะมีมดลูก|ERT อย่างเดียว|biopsy|vaginal packing|Kegel|PFMT|pessary|suction curettage|detorsion เก็บรังไข่|ผ่าตัดเก็บรังไข่|TVS|endometrial sampling|TH \+ BSO \+ staging|ลด BP|ลดความดัน|aspirin|คลอดที่ ≥ 34 wk|คลอด 37 wk|ceftriaxone \+ doxycycline \+ metronidazole × 14 วัน|surgical staging|TAH \+ BSO|carboplatin|UPT|β-hCG|detorsion|hymenotomy|hymenectomy|cruciate incision|acyclovir|valacyclovir|oxytocin|uterotonic|anti-D|EC|PEP|chaperone|karyotype|laparoscopy|ovulation induction|letrozole|insulin|OGTT|MRI|MHT|CCRT|radical hysterectomy|ให้คลอด|GBS prophylaxis|antibiotic|ATB|TSH|คุมกำเนิด|HIV PEP|เก็บหลักฐาน|BPP|non-reactive|painless|painful|GBS|OSCC|quantitative|U/S"""
P=[re.compile('('+r+')') for r in DX.split('|')]; P=re.compile('('+DX+')'); T=re.compile('('+TX+')')
WB=re.compile(r'[A-Za-z]')
def ok(s,a,b):
    if a and WB.match(s[a-1]) and WB.match(s[a]): return False
    if b<len(s) and WB.match(s[b]) and WB.match(s[b-1]): return False
    return not re.search(r'<[^>]*$',s[:a])
def bold(s,ndx,ntx,seen):
    hits=[]
    for R,n in ((P,ndx),(T,ntx)):
        c=0
        for m in R.finditer(s):
            w=m.group(1).lower()
            if w in seen or not ok(s,*m.span()) or any(a<m.end() and m.start()<b for a,b in hits):continue
            hits.append(m.span());seen.add(w);c+=1
            if c>=n:break
    for a,b in sorted(hits,reverse=True):s=s[:a]+'<b>'+s[a:b]+'</b>'+s[b:]
    return s,len(hits)
out={};low=[]
for k,v in d.items():
    r={}
    if '<b>' not in v['interp']:
        r['interp'],n=bold(v['interp'],3,2,set())
        if n<2:low.append((k,'I',n,r['interp']))
    if '<b>' not in v['approach']:
        segs=re.split(r'( · )',v['approach']);seen=set();tot=0
        for i in range(0,len(segs),2):
            segs[i],n=bold(segs[i],1,2 if len(segs)>4 else 3,seen);tot+=n
        r['approach']=''.join(segs)
        if tot<3:low.append((k,'A',tot,r['approach']))
    for f in r: assert re.sub('</?b>','',r[f])==v[f]
    if r:out[k]=r
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
print(len(out));[print(x) for x in low]
for k in list(out)[27:45]:print(k,out[k].get('interp','')[:500],'\n  A',out[k].get('approach','')[:700])
