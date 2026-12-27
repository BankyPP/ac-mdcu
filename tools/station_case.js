/* ชั้นสุดท้ายของวอร์ด (หลัง osce2meq): ใส่เคสและคำถามข้อย่อยเต็มจาก <dir>/station_case.js · แยกข้อย่อยที่รวมหลายคำถาม
   โจทย์ข้างบน = เคส + รายการคำถาม · ข้อย่อยข้างล่าง = ประโยคเดียวกันทุกตัวอักษร (ผู้ใช้สั่ง 26 ธ.ค. 2026)
   เคสที่มาทีละ Part (หลาย parts): ข้างบนมีแต่เคส ไม่ขึ้นคำถามล่วงหน้า · ข้อมูลใหม่ (info) ของแต่ละ Part อยู่ที่เดิม
   q.spx = [ข้อย่อยเดิมของแต่ละข้อย่อยใหม่] + s.fp/s.fs → site/meq.js mqSpl ย้ายคำตอบ/คะแนนเก่ามาให้ · สมาชิกใน High-yield (key#k) เลื่อนตามเลขข้อย่อยใหม่ */
function stationCase(W){
  const sig=p=>{const t=JSON.stringify(p||[]);let h=5381;for(let i=0;i<t.length;i++)h=((h<<5)+h+t.charCodeAt(i))|0;return (h>>>0).toString(36);};   /* = mqSig ใน site/meq.js */
  const CTX0=/\s*[—·(]*\s*(?:(?:ยัง)?(?:ไม่มีประวัติ(?:ประกอบ|หรือผลตรวจ[^·]*|เรื่องการตั้งครรภ์[^·]*|\/[^·]*)|ไม่ได้(?:บอกอายุ|ให้ประวัติ|ให้สัญญาณชีพ)[^·]*|ไม่มีข้อมูล(?:อื่น|เพิ่มเติม|ของผู้ใช้ยา))|ไฟล์ไม่บอกอายุ(?: ถือว่า[^·]*)?)\)?\s*$/;
  const RMS={},cp=x=>JSON.parse(JSON.stringify(x)),QK=L=>{const c={},n={},m=new Map();L.forEach(q=>{const b=q.set+'|'+(q.ro||'')+'|'+q.orig;c[b]=(c[b]||0)+1;});L.forEach(q=>{if(q.hk){m.set(q,q.hk);return;}let b=q.set+'|'+(q.ro||'')+'|'+q.orig;if(c[b]>1)b+='@p'+q.page;if(n[b])b+='~'+(++n[b]);else n[b]=1;m.set(q,b);});return m;};
  for(const a of ['OS','MQ']){const L=W[a]||[],K=QK(L),RM=RMS[a]={};L.forEach(q=>{const e=q._sc;if(!e)return;delete q._sc;
    const P=Array.isArray(q.parts)&&q.parts.length?q.parts:[{subs:q.subs||[]}],old=P.flatMap(p=>p.subs||[]),part=[];P.forEach((p,i)=>(p.subs||[]).forEach(()=>part.push(i)));
    const st=a==='OS'||!!q.mst,m0=/^\s*(?:SA\s*)?(\S+?)\.\d+/.exec(String((old[0]||{}).q||'').replace(/<[^>]+>/g,'')),base=m0?m0[1]:(String(q.num||q.orig||'').match(/\d.*/)||['1'])[0].replace(/\s.*$/,'');
    let nx=0;const cnt={};e.s.forEach(x=>{if(Array.isArray(x))cnt[x[1]]=(cnt[x[1]]||0)+1;});const seen={},T=[],N=[],from=[],pi=[];
    e.s.forEach((x,i)=>{let s,f;if(typeof x==='string'){f=++nx;s=old[f-1];s.q=x;}
      else{f=x[1];nx=Math.max(nx,f);const o=old[f-1];seen[f]=(seen[f]||0)+1;s=Object.assign({},o,{marks:x[2],ans:x[4],points:[],kw:[]});delete s.crit;delete s.secs;delete s.lim;if(seen[f]<cnt[f])delete s.exp;
        const cr=[],fp=[],keep=(o.points||[]).length;x[3].forEach(p=>{if(typeof p==='number'){s.points.push(cp(o.points[p]));s.kw.push(cp((o.kw||[])[p]||[]));if((o.crit||[]).includes(p))cr.push(s.points.length-1);fp.push(p);}else{s.points.push(p[0]);s.kw.push(p[1]);fp.push(-1);}});
        if(cr.length)s.crit=cr;if(cnt[f]>1){delete s.rubric;delete s.qx;delete s.auto;if(seen[f]>1)delete s.gray;if(seen[f]<cnt[f])delete s.kimg;}s.fp=fp;s.fs=sig(o.points);s.tags=(o.tags||[]).slice();s.q=x[0];}
      T.push(s.q);s.q=(st?base+'.'+(i+1)+' ':q.sa&&e.s.length>1?(i+1)+'. ':'')+s.q;N.push(s);from.push(f-1);pi.push(part[f-1]);});
    if(e.s.some(Array.isArray)){q.spx=from;q.spt=q._t0;}delete q._t0;
    if(!st&&q.sa){q.scv=1;N.forEach(s=>{if(/^ถามความรู้/.test(s.ctx||''))delete s.ctx;});}   /* short answer ของแท็บ MEQ: หน้าเว็บโชว์เคส + รูปข้างบน แล้วคำถามเต็มแต่ละข้อย่อย (site/meq.js) */
    if(P.length===1){P[0].subs=N;q.parts=P;q.stem=e.c+(T.length===1?'<br>'+T[0]:T.map((t,i)=>'<br>'+(i+1)+'. '+t).join(''));}
    else{P.forEach((p,j)=>{p.subs=N.filter((s,i)=>pi[i]===j);});q.stem=e.c;}
    if(q.subs)q.subs=N;
    for(const i in e.info||{})P[i-1].info=e.info[i];   /* ข้อมูลใหม่ของ Part ที่เดิมบอกคำตอบ */
    if(e.alt)q.imgAlt=e.alt;   /* คำบรรยายแทนรูปที่เดิมบอกคำตอบ */
    if(e.img){q.img=e.img;}if(e.kimg)q.kimg=[...new Set([].concat(q.kimg||[],e.kimg))];   /* รูปโจทย์ที่มีเฉลยติดมา → รูปปิดชื่อ, รูปเดิมไปโชว์หลังตอบ */
    /* ช่อง "เคสส่วนที่เกี่ยวกับข้อนี้": ตัดท้าย "ไม่มีประวัติประกอบ / ไม่ได้บอกอายุ / ยังไม่มีข้อมูลอื่น" ที่ไม่จริงแล้วหลังมีเคสใหม่ */
    N.forEach(s=>{if(s.ctx)s.ctx=s.ctx.replace(CTX0,'').trim()||undefined;});
    for(const k in e.rx||{})for(const [o,n] of e.rx[k])if(typeof q[k]==='string')q[k]=q[k].replace(o,()=>n);
    const hk=K.get(q);if(from.some((f,i)=>f!==i)||from.length!==old.length)from.forEach((f,i)=>{(RM[hk+'#'+(f+1)]=RM[hk+'#'+(f+1)]||[]).push(hk+'#'+(i+1));});});}
  const fx=RM=>x=>{if(x&&typeof x==='object'&&Array.isArray(x.members))x.members=[...new Set(x.members.flatMap(k=>RM[k]||[k]))];};
  const S=W.SUMM;if(S){[['MEQ','MQ'],['OSCE','OS']].forEach(([t,a])=>(S[t]||[]).forEach(d=>(d.groups||[]).forEach(g=>(g.sections||[]).forEach(fx(RMS[a]||{})))));Object.values(S.MEQS||{}).forEach(fx(RMS.MQ||{}));}}   /* key ของ MEQ กับ OSCE ซ้ำกันได้ (Med) จึงแยกตารางเลื่อนเลข */
if(typeof module!=='undefined'&&module.exports)module.exports=stationCase;
