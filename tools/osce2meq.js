/* ข้อ OSCE ที่ไม่มีอาจารย์ = ข้อเขียนตอบ → แท็บ MEQ (ผู้ใช้สั่ง 17 ธ.ค. 2026 — วอร์ดที่ตั้ง config "osceToMEQ": true ตอนนี้ = Subspe Sx MDCU)
   ไฟล์ข้อมูลยังอยู่ที่ <dir>/osce_b*.js เหมือนเดิม (uid "OS|…" ไม่เปลี่ยน → โน้ต ★ คะแนนเดิมตามไปด้วย) · ฟังก์ชันนี้รันหลังโหลดข้อมูลวอร์ดครบ (build_site.py ฝังไว้ท้ายข้อมูลวอร์ด · tools/sumlib.js เรียกตรง)
   ทำ: (1) W.OS ที่ไม่มี ex → W.MQ (q.mst=1, q.xt=[แบบข้อ], s.tags=[tag medical]) (2) สรุป High-yield MEQ (<dir>/meq_hy_*.js → MT.HY; แยกขาดจาก sum_osce_*.js แล้ว) → W.SUMM.MEQ 2 มุมมอง: vw "x" = แบบข้อ, vw "m" = เรื่อง medical
   เนื้อสรุปเก็บครั้งเดียวใน W.SUMM.MEQS {id: section} แล้ว groups อ้าง id · MT = <dir>/meq_tags.js */
function osce2meq(W,cfg,MT){
  const L=W.OS,base=q=>q.set+'|'+(q.ro||'')+'|'+q.orig,c={},seen={},su={};
  L.forEach(q=>{c[base(q)]=(c[base(q)]||0)+1;});
  L.forEach(q=>{let b=base(q);if(c[b]>1)b+='@p'+q.page;if(seen[b])b+='~'+(++seen[b]);else seen[b]=1;q.hk=b;   /* key เดิมของสรุป High-yield */
    if(!q.ukey){let u='OS|'+q.set+'|'+q.file+'|'+q.page+'|'+q.orig;if(su[u])u+='#'+(++su[u]);else su[u]=1;q.ukey=u;}});
  const split=t=>String(t||'').split('|').filter(Boolean),mv=[],it={};
  L.filter(q=>!q.ex).forEach(q=>{const e=(MT.T||{})[q.hk]||(MT.T||{})[base(q)];q.mst=1;q.xt=[e?e[0]:q.topic||'spot'];if(!e)q.noTag=1;q.topic=q.xt[0];const np=(MT.NP||{})[q.hk];if(np)q.np=np;
    let k=0;(Array.isArray(q.parts)&&q.parts.length?q.parts:[{subs:q.subs||[]}]).forEach(p=>(p.subs||[]).forEach(s=>{s.tags=e?split(Array.isArray(e[1])?e[1][k]:e[1]):[];k++;it[q.hk+'#'+k]={x:q.xt[0],t:s.tags,rot:q.set+' '+(q.ro||'')};}));mv.push(q);});
  W.MQ=W.MQ||[];mv.forEach(q=>W.MQ.push(q));W.OS=L.filter(q=>q.ex);
  if(!W.SUMM||!(MT.HY||[]).length)return;
  /* เรื่องทั้งหมดที่มีข้อ MEQ */
  const S={},badM=[];MT.HY.forEach(t=>t.groups.forEach(g=>g.sections.forEach(x=>{const m=(x.members||[]).filter(k=>it[k]||!badM.push(t.tag+':'+x.id+' '+k));if(m.length)S[t.tag+':'+x.id]={x,m,g:g.title,src:t.tag};})));
  const tw={};(MT.TWIN||[]).forEach(a=>{const b=a.filter(i=>S[i]);if(b.length)b.forEach(i=>{tw[i]=b;});});
  const strip=s=>String(s).replace(/<[^>]+>/g,'').toLowerCase().replace(/[-‐-―]+/g,'-').replace(/\s+/g,' ').trim(),uniq=a=>{const h=new Set();return a.filter(x=>{const k=strip(x);if(h.has(k))return false;h.add(k);return true;});};
  const D={},done=new Set(),nm=k=>(cfg.meqTypes||[]).find(t=>t.id===k);
  Object.keys(S).forEach(i=>{if(done.has(i))return;const a=(tw[i]||[i]).slice().sort((p,q)=>S[q].m.length-S[p].m.length);a.forEach(x=>done.add(x));
    const P=S[a[0]],y=Object.assign({},P.x,{id:a[0].replace(':','-'),members:[...new Set(a.flatMap(x=>S[x].m))]});
    if(a.length>1){y.asked=uniq(a.flatMap(x=>S[x].x.asked||[]));y.kw=uniq(a.flatMap(x=>S[x].x.kw||[]));
      y.alt=a.slice(1).map(x=>{const z=S[x].x,o={title:z.title};['trend','flow','pattern','ddx','pearls'].forEach(f=>{if(z[f]&&z[f].length)o[f]=z[f];});return o;});}
    D[y.id]={y,tags:[...new Set(a.flatMap(x=>split((MT.SEC||{})[x])))],gs:a.reduce((o,x)=>{o[S[x].src]=o[S[x].src]||S[x].g;return o;},{})};});
  const OWN=['inst','suture','path'],tagOf=d=>d.tags[0]||'อื่น ๆ',nRot=m=>new Set(m.map(k=>it[k].rot)).size;
  const mk=(vw,key,has,gname,gord)=>{const by={};Object.keys(D).forEach(id=>{const d=D[id],m={};d.y.members.forEach(k=>has(it[k],d).forEach(t=>(m[t]=m[t]||[]).push(k)));
      Object.keys(m).forEach(t=>{const g=gname(d,t,m[t]),G=(by[t]=by[t]||{});(G[g]=G[g]||[]).push({id,n:m[t].length,r:nRot(m[t])});});});
    return Object.keys(by).map(t=>{const G=by[t],sz=g=>G[g].reduce((a,e)=>a+e.n,0);return {tag:t,vw,title:key(t),intro:vw==='x'?(MT.INTRO||{})[t]:undefined,
      groups:Object.keys(G).sort((a,b)=>(gord?gord(a)-gord(b):0)||sz(b)-sz(a)).map(g=>({title:g,sections:G[g].sort((a,b)=>b.r-a.r||b.n-a.n).map(e=>e.id)}))};});};
  const tn=k=>(nm(k)||{name:k}).name,ti=n=>{const i=(cfg.meqTypes||[]).findIndex(t=>t.name===n);return i<0?99:i;};
  const X=mk('x',tn,i=>[i.x],(d,t)=>OWN.includes(t)?(d.gs[t]||d.gs.inst||d.gs.suture||d.gs.path||tagOf(d)):tagOf(d));
  const M=mk('m',t=>t,(i,d)=>i.t.filter(t=>d.tags.includes(t)),(d,t,m)=>{const n={};m.forEach(k=>{n[it[k].x]=(n[it[k].x]||0)+1;});return tn(Object.keys(n).sort((a,b)=>n[b]-n[a])[0]);},ti);
  W.SUMM.MEQ=(W.SUMM.MEQ||[]).concat(X,M);Object.defineProperty(W,'_hyBad',{value:badM,enumerable:false});W.SUMM.MEQS={};Object.keys(D).forEach(id=>{W.SUMM.MEQS[id]=D[id].y;});}
if(typeof module!=='undefined'&&module.exports)module.exports=osce2meq;
