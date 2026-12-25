#!/usr/bin/env python3
"""ช่อง "สิ่งที่เขียนไว้ในไฟล์" (notes) ครบทุกอย่างในหน้าไฟล์ — ผู้ใช้สั่ง 25 ธ.ค. 2026 (brief: kit78/BRIEF_NOTES.md)
ต้นฉบับ: parts/notes_full/<slug>/*.json = {key: notes | "OK"}  · slug = data_ped / data_obgyn / si_data_obgyn
  key ของ MCQ = แบบเดียวกับแพตช์ parts/explain · key ของ MEQ/OSCE ขึ้นต้น "MQ:" / "OS:" + set|ro|orig[@p<page>][~n]
ผลลัพธ์: MCQ → parts/explain/<slug>/zx_notes.json (แล้วรัน tools/explain_build.py <slug>) · MEQ/OSCE → <dir>/notes.js
ทุก MCQ ได้โจทย์ที่พิมพ์ในไฟล์ (gray) นำหน้า ถ้า notes ยังไม่มี
  python3 tools/notes_build.py data_ped"""
import glob,json,os,re,subprocess,sys,html
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(R)
T=lambda s:html.unescape(re.sub(r'<[^>]+>',' ',s or ''))
TK=lambda s:[w.lower() for w in re.findall(r'[A-Za-z0-9.%]+|[\u0e00-\u0e7f]+',T(s))]
LT=re.compile(r'<(?!/?(?:b|i|u|br|sup|sub|small|p|ul|li|ol|table|tr|td|th|div)\b)')
esc=lambda s:LT.sub('&lt;',s or '')
def cover(a,b):
    """สัดส่วนของข้อความ a (ตัดช่องว่าง) ที่มีอยู่แล้วใน b — เทียบทีละ 8 ตัวอักษร"""
    n=lambda s:re.sub(r'[\s·.,:;"“”‘’\'()\-–—]+','',T(s)).lower();a,b=n(a),n(b)
    if len(a)<8: return 1.0 if a in b else 0.0
    g=[a[i:i+8] for i in range(0,len(a)-7,4)];return sum(x in b for x in g)/len(g)
def fill(v,q,subs=()):
    v=v.replace('{{GRAY}}',esc(q.get('gray')))
    for i,s in enumerate(subs,1): v=v.replace('{{KEY%d}}'%i,esc(s.get('key'))).replace('{{Q%d}}'%i,esc(s.get('gray') or s.get('q')))
    return v
SHORT=lambda q:('...' in (q.get('gray') or '')) and len(T(q['stem']))>1.15*len(T((q.get('gray') or '').split(' — ')[0]))
def main(slug):
    d=slug.replace('si_','si/',1) if slug.startswith('si_') else slug
    P={}
    for f in sorted(glob.glob(f'parts/notes_full/{slug}/*.json')): P.update(json.load(open(f,encoding='utf-8')))
    zx=f'parts/explain/{slug}/zx_notes.json'
    if os.path.exists(zx): os.remove(zx);subprocess.run([sys.executable,'tools/explain_build.py',slug],check=True,capture_output=True,env={**os.environ,'NOTES_SKIP':'1'})
    subprocess.run(['node','kit78/dump.js',d,'/tmp/_nb.json'],check=True,capture_output=True);QB=json.load(open('/tmp/_nb.json'))
    O={};st=dict(ใหม่=0,เติมโจทย์=0,คงเดิม=0)
    for k,q in QB.items():
        v=P.get(k);old=q.get('notes') or '';g=q.get('gray') or '';book=q['set']=='YUZU'
        if v and v.startswith('SEG:'):   # Gyne SI: แทนเฉพาะท่อนที่ถอดจากไฟล์ Key
            L=old.split('<br>');P0=lambda x:re.sub(r'<[^>]+>','',x);a=next(i for i,x in enumerate(L) if re.match(r'ไฟล์ Key|ไฟล์เฉลย',P0(x)))
            z=next((i for i in range(a+1,len(L)) if re.match(r'ไฟล์รวมแยกบท|หมายเหตุในไฟล์|บันทึกท้ายเฉลย|ที่ปรับในเว็บ',P0(L[i]))),len(L))
            n='<br>'.join(L[:a]+[v[4:]]+L[z:]);st['ใหม่']+=1
        elif v and v!='OK': n=fill(v,q);st['ใหม่']+=1
        else: n=re.sub(r'ตามข้อความ(?:ในไฟล์|ด้านบน|ในโพสต์)|โจทย์และช้อย [\d–\-]+ ตามข้อความด้านบน',lambda m:esc(g),old,count=1) if g else old
        n=re.sub(r'^<b>ตัวพิมพ์ในไฟล์','<b>โจทย์ที่พิมพ์ในไฟล์',n)
        if book and not re.match(r'ปก|^cov',str(q['orig'])) and 'แต่งเอง' not in n[:60] and 'พิมพ์ในหนังสือ' not in n:
            n=f"<b>โจทย์ที่พิมพ์ในหนังสือ (หน้า {q.get('page')}):</b> "+(esc(g) or esc(q['stem'])+' '+' · '.join(f'{"ABCDEFGH"[i]}. {esc(o)}' for i,o in enumerate(q['opts'])))+'<br>'+n
        elif g and not book and cover(g,n)<0.8 and re.match(r'<b>โจทย์ที่พิมพ์ในไฟล์[^<]*</b>',n):
            n=re.sub(r'^(<b>โจทย์ที่พิมพ์ในไฟล์[^<]*</b>)\s*',lambda m:m.group(1)+' '+esc(g)+'<br><b>บันทึก:</b> ',n)
        elif g and not book and cover(g,n)<0.8:
            n=f"<b>โจทย์ที่พิมพ์ในไฟล์ (หน้า {q.get('page')}):</b> {esc(g)}"+('<br><b>เฉลยและบันทึกในไฟล์:</b> '+n if n.strip() else '<br><b>เฉลยในไฟล์:</b> ไม่มี · ไม่มีลายมือ')
        if SHORT(q): n+='<br><b>หมายเหตุ:</b> ข้อความพิมพ์ช่วงที่เป็น "..." คือส่วนที่ถอดย่อไว้ตอนลงข้อสอบ เนื้อหาเต็มอยู่ในโจทย์ด้านบน'
        n=re.sub(r'(ข้อ(?:ถัดไป)?)(\s*\d)',r'\1&#8203;\2',n)   # เลขข้อของไฟล์ ไม่ใช่เลขข้อในเว็บ — กันแอปแปลงเป็นลิงก์
        if n!=old:
            O[k]={'notes':n}
            if not(v and v!='OK'): st['เติมโจทย์']+=1
        else: st['คงเดิม']+=1
        if q['set']=='SI134' and re.match(r'<b>(Key|เฉลยแนว)',q.get('key') or ''):   # ช่อง key ของ SI134 เดิมข้อความขาดตรง < และสระเพี้ยน → ใช้ท่อนที่ถอดใหม่
            m=re.search(r'ไฟล์เฉลย ลำดับ [^—<]*—\s*(.*?)(?:<br>(?=(?:<[^>]+>)*ที่ปรับในเว็บ)|$)',n,re.S)
            if m: O.setdefault(k,{})['key']=re.sub(r'<br>',' · ',m.group(1)).strip()
    json.dump(O,open(zx,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
    M={k:v for k,v in P.items() if re.match(r'(MQ|OS):',k) and v!='OK'}
    if os.path.exists(f'{d}/notes.js'): os.remove(f'{d}/notes.js')
    mo=json.loads(subprocess.run(['node','-e',"const {load}=require('./tools/sumlib');const W=load(process.argv[1],{raw:1});console.log(JSON.stringify([W.MQ,W.OS]))",d],check=True,capture_output=True,text=True).stdout)
    for t,L in zip(('MQ','OS'),mo):   # โจทย์ในไฟล์ + คีย์ที่ยังไม่อยู่ใน notes → เติมนำหน้า
        c={};seen={};b=lambda q:f"{q['set']}|{q.get('ro') or ''}|{q['orig']}"
        for q in L: c[b(q)]=c.get(b(q),0)+1
        for q in L:
            k=b(q)
            if c[k]>1: k+=f"@p{q.get('page')}"
            seen[k]=seen.get(k,0)+1
            if seen[k]>1: k+=f"~{seen[k]}"
            k=t+':'+k;subs=[x for p in (q.get('parts') or [{'subs':q.get('subs') or []}]) for x in p.get('subs') or []]
            if k in P or slug.startswith('si_'): continue   # เทียบรูปหน้าไฟล์แล้ว (หรือ OCR ผ่าน) ไม่ต้องเติม
            v=M.get(k) or q.get('notes') or '';full=fill(v,q,subs);pre=''
            if q.get('gray') and cover(q['gray'],full)<0.8:
                pre+='<b>โจทย์ที่พิมพ์ในไฟล์:</b> {{GRAY}}';sq=[i for i,x in enumerate(subs,1) if x.get('gray') and cover(x['gray'],full+' '+q['gray'])<0.8]
                pre+=''.join(f'<br>{{{{Q{i}}}}}' for i in sq)+'<br>'
            ky=[i for i,x in enumerate(subs,1) if x.get('key') and not re.match(r'ไม่มีเฉลย|ไม่มีคีย์',x['key']) and cover(x['key'],full)<0.7]
            if ky: pre+='<b>เฉลยในไฟล์:</b> '+'<br>'.join(f'{{{{KEY{i}}}}}' for i in ky)+'<br>'
            if pre: M[k]=pre+v;st['MEQ/OSCE เติมโจทย์-คีย์']=st.get('MEQ/OSCE เติมโจทย์-คีย์',0)+1
    if M:
        js=f"/* AUTO-GENERATED by tools/notes_build.py จาก parts/notes_full/{slug} — อย่าแก้มือ */\n(function(){{const N="+json.dumps(M,ensure_ascii=False,separators=(',',':')).replace('</script','<\\/script')+""";
const hit={},H=s=>String(s==null?"":s).replace(/<(?!\\/?(?:b|i|u|br|sup|sub)\\b)/g,"&lt;");
[["MQ",W.MQ],["OS",W.OS]].forEach(([t,L])=>{const c={},seen={};(L||[]).forEach(q=>{const b=q.set+"|"+(q.ro||"")+"|"+q.orig;c[b]=(c[b]||0)+1;});
 (L||[]).forEach(q=>{const b=q.set+"|"+(q.ro||"")+"|"+q.orig;let k=b;if(c[b]>1)k+="@p"+q.page;seen[k]=(seen[k]||0)+1;if(seen[k]>1)k+="~"+seen[k];k=t+":"+k;const v=N[k];if(!v)return;hit[k]=1;
  const S=[];(Array.isArray(q.parts)&&q.parts.length?q.parts:[{subs:q.subs||[]}]).forEach(p=>(p.subs||[]).forEach(s=>S.push(s)));
  q.notes=v.replace(/\\{\\{GRAY\\}\\}/g,()=>H(q.gray)).replace(/\\{\\{(KEY|Q)(\\d+)\\}\\}/g,(m,a,n)=>{const s=S[n-1]||{};return H(a==="KEY"?s.key:(s.gray||s.q));});});});
if(typeof console!=="undefined")Object.keys(N).forEach(k=>{if(!hit[k])console.warn("notes.js: no question for",k);});})();
"""
        open(f'{d}/notes.js','w',encoding='utf-8').write(js)
    left=sum('ตามข้อความในไฟล์' in v['notes'] for v in O.values() if 'notes' in v)
    print(slug,len(QB),'MCQ',st,'· MEQ/OSCE',len(M),'· ยังเหลือ "ตามข้อความในไฟล์"',left,'· key ไม่ตรงข้อ',[k for k in P if not re.match(r'(MQ|OS):',k) and k not in QB][:5])
    return QB,O
if __name__=='__main__':
    for s in sys.argv[1:]: main(s)
