/* ชั้นสุดท้ายของวอร์ด (หลัง osce2meq): ใส่เคสและคำถามข้อย่อยเต็มจาก <dir>/station_case.js · แยกข้อย่อยที่รวมหลายคำถาม
   โจทย์ข้างบน = เคส + รายการคำถาม · ข้อย่อยข้างล่าง = ประโยคเดียวกันทุกตัวอักษร (ผู้ใช้สั่ง 26 ธ.ค. 2026)
   q.spx = [ข้อย่อยเดิมของแต่ละข้อย่อยใหม่] + s.fp/s.fs → site/meq.js mqSpl ย้ายคำตอบ/คะแนนเก่ามาให้ · สมาชิกใน High-yield (key#k) เลื่อนตามเลขข้อย่อยใหม่ */
function stationCase(W){
  const sig=p=>{const t=JSON.stringify(p||[]);let h=5381;for(let i=0;i<t.length;i++)h=((h<<5)+h+t.charCodeAt(i))|0;return (h>>>0).toString(36);};   /* = mqSig ใน site/meq.js */
  const RM={},cp=x=>JSON.parse(JSON.stringify(x)),QK=L=>{const c={},n={},m=new Map();L.forEach(q=>{const b=q.set+'|'+(q.ro||'')+'|'+q.orig;c[b]=(c[b]||0)+1;});L.forEach(q=>{if(q.hk){m.set(q,q.hk);return;}let b=q.set+'|'+(q.ro||'')+'|'+q.orig;if(c[b]>1)b+='@p'+q.page;if(n[b])b+='~'+(++n[b]);else n[b]=1;m.set(q,b);});return m;};
  for(const a of ['OS','MQ']){const L=W[a]||[],K=QK(L);L.forEach(q=>{const e=q._sc;if(!e)return;delete q._sc;
    const P=Array.isArray(q.parts)&&q.parts.length?q.parts:[{subs:q.subs||[]}],old=P.flatMap(p=>p.subs||[]),part=[];P.forEach((p,i)=>(p.subs||[]).forEach(()=>part.push(i)));
    const m0=/^\s*(?:SA\s*)?(\S+?)\.\d+/.exec(String((old[0]||{}).q||'').replace(/<[^>]+>/g,'')),base=m0?m0[1]:String(q.num||q.orig||'').replace(/^\D+/,'')||'1';
    let nx=0;const cnt={};e.s.forEach(x=>{if(Array.isArray(x))cnt[x[1]]=(cnt[x[1]]||0)+1;});const seen={},N=[],from=[],pi=[];
    e.s.forEach((x,i)=>{let s,f;if(typeof x==='string'){f=++nx;s=old[f-1];s.q=x;}
      else{f=x[1];nx=Math.max(nx,f);const o=old[f-1];seen[f]=(seen[f]||0)+1;s=Object.assign({},o,{marks:x[2],ans:x[4],points:[],kw:[]});delete s.crit;delete s.secs;delete s.lim;if(seen[f]<cnt[f])delete s.exp;
        const cr=[],fp=[],keep=(o.points||[]).length;x[3].forEach(p=>{if(typeof p==='number'){s.points.push(cp(o.points[p]));s.kw.push(cp((o.kw||[])[p]||[]));if((o.crit||[]).includes(p))cr.push(s.points.length-1);fp.push(p);}else{s.points.push(p[0]);s.kw.push(p[1]);fp.push(-1);}});
        if(cr.length)s.crit=cr;if(o.rubric&&cnt[f]>1)delete s.rubric;s.fp=fp;s.fs=sig(o.points);s.tags=(o.tags||[]).slice();s.q=x[0];}
      s.q=base+'.'+(i+1)+' '+s.q;N.push(s);from.push(f-1);pi.push(part[f-1]);});
    if(e.s.some(Array.isArray)){q.spx=from;q.spt=q._t0;}delete q._t0;
    if(P.length===1){P[0].subs=N;q.parts=P;const T=N.map(s=>s.q.slice(base.length+2+String(N.indexOf(s)+1).length));q.stem=e.c+(T.length===1?'<br>'+T[0]:T.map((t,i)=>'<br>'+(i+1)+'. '+t).join(''));}
    else{P.forEach((p,j)=>{p.subs=N.filter((s,i)=>pi[i]===j);});q.stem=e.c;}
    if(q.subs)q.subs=N;
    if(e.alt)q.imgAlt=e.alt;   /* คำบรรยายแทนรูปที่เดิมบอกคำตอบ */
    if(e.img){q.img=e.img;}if(e.kimg)q.kimg=[...new Set([].concat(q.kimg||[],e.kimg))];   /* รูปโจทย์ที่มีเฉลยติดมา → รูปปิดชื่อ, รูปเดิมไปโชว์หลังตอบ */
    for(const k in e.rx||{})for(const [o,n] of e.rx[k])if(typeof q[k]==='string')q[k]=q[k].replace(o,()=>n);
    const hk=K.get(q);if(from.some((f,i)=>f!==i)||from.length!==old.length)from.forEach((f,i)=>{(RM[hk+'#'+(f+1)]=RM[hk+'#'+(f+1)]||[]).push(hk+'#'+(i+1));});});}
  const fix=x=>{if(x&&typeof x==='object'&&Array.isArray(x.members))x.members=[...new Set(x.members.flatMap(k=>RM[k]||[k]))];};
  const S=W.SUMM;if(S){['MEQ','OSCE'].forEach(t=>(S[t]||[]).forEach(d=>(d.groups||[]).forEach(g=>(g.sections||[]).forEach(fix))));Object.values(S.MEQS||{}).forEach(fix);}}
if(typeof module!=='undefined'&&module.exports)module.exports=stationCase;
