// ด่านความยาว + ตัวหนาของเฉลย (กฎใหม่ ผู้ใช้สั่ง 29 ธ.ค. 2026 08:30 แทนเพดานรายช่องเดิมทั้งหมด)
// ตัวเลขอยู่ใน tools/len_rule.json ที่เดียว: interp+why+wrong+trap+summary รวม 2,341–3,052 ตัวอักษร · แต่ละช่องยาวเท่าไรก็ได้ · mnemonic/opinion/variants ประมาณข้อ 76C Plastic 7
// ตรวจ MCQ ข้อสอบเก่า + Unit round ทุกวอร์ดทุกเว็บ · build_site.py และ explain_build.py เรียกเอง → ไม่ผ่าน = build หยุด ขึ้นเว็บไม่ได้
// node tools/style_gate.js --all | <DIR> …            ตรวจ
// node tools/style_gate.js --left [DIR …]             นับข้อที่ยังไม่เข้ากฎ (รวมข้อเก่าที่ยกเว้นไว้) ต่อชุด + key ถัดไป
// node tools/style_gate.js --keep <DIR> "<key>" …     แก้จุดเล็ก ๆ ในข้อ "เก่า" โดยยังไม่ทำทั้งข้อใหม่ (ข้อใหม่ใช้ไม่ได้ · ใช้เฉพาะเมื่อผู้ใช้สั่งแก้แค่จุดนั้น)
// ข้อที่มีอยู่ก่อนกฎนี้และยังไม่เข้ากฎ จำไว้ใน tools/style_old_29dec.bin → ไม่บล็อก แต่แก้เมื่อไรต้องเข้ากฎใหม่ทั้งข้อ · ห้ามเติมไฟล์นี้เพื่อให้ข้อใหม่ผ่าน
const fs=require('fs'),path=require('path'),crypto=require('crypto');const R=path.join(__dirname,'..'),BIN=path.join(__dirname,'style_old_29dec.bin');
const T=x=>String(x||'').replace(/<[^>]+>/g,'').replace(/&gt;/g,'>').replace(/&lt;/g,'<').replace(/&amp;/g,'&').replace(/\s+/g,' ').trim();
const RULE=JSON.parse(fs.readFileSync(path.join(__dirname,'len_rule.json'),'utf8'));   // กฎความยาว 29 ธ.ค. 2026: รวม 5 ช่องต้องอยู่ในช่วง core · แต่ละช่องยาวเท่าไรก็ได้
const LIM=RULE;
const boldLen=x=>(String(x).match(/<b>[\s\S]*?<\/b>/g)||[]).map(T).join('').length;
const h=s=>crypto.createHash('md5').update(s).digest().readUInt32BE(0);
const js=v=>typeof v==='string'?v:JSON.stringify(v===undefined?'':v);
const sum=a=>a.reduce((n,x)=>n+T(js(x)).length,0);
const core=q=>T(q.interp).length+T(q.why).length+sum(Object.values(q.wrong||{}))+T(q.trap).length+sum(q.summary||[]);
// คืน [{f, m, id}] · id = hash ของข้อความ · ช่อง "ความรู้" ผูกทั้ง 5 ช่องรวมกัน → แก้ข้อเก่าแม้ช่องเดียว = ทั้งข้อต้องเข้ากฎใหม่
function check(q,kind){
  const out=[],m=[],n0=T(js(q.stem));
  const c=core(q),[lo,hi]=RULE.core;
  if(c<lo)m.push(`รวม 5 ช่องสั้น ${c}<${lo} (ขาด ${lo-c})`);if(c>hi)m.push(`รวม 5 ช่องยาว ${c}>${hi} (เกิน ${c-hi})`);
  for(const f of ['interp','why','trap']){const n=T(q[f]).length;if(n<RULE.floor)m.push(f+' ว่าง/สั้นมาก');else if(!/<b>/.test(q[f]))m.push(f+' ไม่มีตัวหนา');else if(boldLen(q[f])>.9*n)m.push(f+' หนาทั้งช่อง');}
  const w=q.wrong||{},need=Math.max(0,(q.opts||[]).length-1);if(Object.keys(w).length<need)m.push(`wrong มี ${Object.keys(w).length}/${need} ช้อย`);
  for(const [k,x] of Object.entries(w)){const n=T(x).length;if(n<RULE.floor)m.push('wrong '+k+' ว่าง/สั้นมาก');else if(!/<b>/.test(x))m.push('wrong '+k+' ไม่มีตัวหนา');else if(boldLen(x)>.9*n)m.push('wrong '+k+' หนาทั้งช้อย');}
  const sm=(q.summary||[]).map(js);if(sm.length<RULE.summary_min_bullets)m.push(`summary ${sm.length} bullet`);
  const nb=sm.map((x,i)=>/<b>/.test(x)?0:i+1).filter(Boolean);if(nb.length)m.push(`summary บรรทัด ${nb.join(',')} ไม่มีตัวหนา`);
  if(m.length)out.push({f:'ความรู้',m:m.join(', '),n:c,id:h('CORE\u0001'+n0+'\u0001'+['interp','why','wrong','trap','summary'].map(f=>js(q[f])).join('\u0001'))});
  for(const f of ['mnemonic','opinion','variants']){const v=q[f],a=Array.isArray(v)?v.map(js):[v||''],n=sum(a),e=[],R0=RULE[f];
    if(n<R0[0])e.push(`สั้น ${n}<${R0[0]}`);if(n>R0[1]&&!(f==='opinion'&&/ไม่เห็นด้วย/.test(js(v))&&n<=450))e.push(`ยาว ${n}>${R0[1]}`);
    if(f==='variants'&&a.length!==RULE.variants_n)e.push(`${a.length} ข้อ (ต้อง ${RULE.variants_n})`);
    if(a.some(x=>!/<b>/.test(x)))e.push('ตัวหนาไม่ครบ');
    if(e.length)out.push({f,m:e.join(', '),id:h(f+'\u0001'+n0+'\u0001'+js(v))});}
  return out;}
function bank(dir){   // [[key, q, kind]]
  const out=[];
  if(fs.readdirSync(path.join(R,dir)).some(f=>/^data_b\d+\.js$/.test(f))){process.env.DIR=dir;const {QB}=require(__dirname+'/load.js')();for(const q of QB)out.push([q.set+'|'+(q.ro||'')+'|'+q.orig,q,'ac']);}
  for(const f of fs.readdirSync(path.join(R,dir)).filter(f=>/^unit_.*\.js$/.test(f)).sort()){let got=null;const s=fs.readFileSync(path.join(R,dir,f),'utf8').replace(/const U=o=>\{[\s\S]*?return o;\};/,'const U=o=>o;');
    new Function('W',s)({UNIT:{push:o=>{got=o;}}});for(const q of (got||{}).QB||[])out.push([f.slice(5,-3)+' ข้อ '+q.n,q,'unit']);}
  return out;}
const allDirs=()=>[...fs.readdirSync(R).filter(d=>/^data(_|$)/.test(d)),...fs.readdirSync(R).filter(d=>fs.existsSync(path.join(R,d,'config.json'))&&fs.statSync(path.join(R,d)).isDirectory()).flatMap(i=>fs.readdirSync(path.join(R,i)).filter(d=>/^data(_|$)/.test(d)).map(d=>i+'/'+d))].filter(d=>fs.statSync(path.join(R,d)).isDirectory());
const load=()=>{const s=new Set();if(fs.existsSync(BIN)){const b=fs.readFileSync(BIN);for(let i=0;i+4<=b.length;i+=4)s.add(b.readUInt32BE(i));}return s;};
const save=s=>{const a=[...s].sort((x,y)=>x-y),b=Buffer.alloc(a.length*4);a.forEach((x,i)=>b.writeUInt32BE(x,i*4));fs.writeFileSync(BIN,b);};
const known=q=>h('OLD\u0001'+T(js(q.stem)));   // ข้อเก่าที่มีอยู่ก่อนตั้งด่าน
module.exports={check,core,bank,allDirs,load,LIM,RULE,T,BIN};
if(require.main===module){
  const a=process.argv.slice(2);
  if(a[0]==='--init'){if(fs.existsSync(BIN))throw new Error('ตั้งไปแล้ว 29 ธ.ค. 2026 ห้ามตั้งใหม่ (จะทำให้ข้อใหม่ที่ไม่ผ่านหลุดด่าน)');const s=new Set();let n=0,q0=0;for(const d of allDirs())for(const [,q,k] of bank(d)){q0++;const e=check(q,k);if(e.length){n++;s.add(known(q));e.forEach(x=>s.add(x.id));}}save(s);console.log(`จำข้อความเดิม ${s.size} รายการ · ${n}/${q0} ข้อ`);process.exit(0);}
  if(a[0]==='--left'){let N=0,X=0;for(const d of a.length>1?a.slice(1):allDirs()){const g={},nx=[];for(const [k,q,kd] of bank(d)){const e=check(q,kd),s=kd==='unit'?'Unit '+k.split(' ')[0]:k.split('|').slice(0,2).join('|');const r=g[s]??=[0,0,0,0];r[0]++;N++;if(e.length){r[1]++;X++;const c=core(q);if(c<RULE.core[0])r[2]++;if(c>RULE.core[1])r[3]++;if(kd==='ac')nx.push(k);}}
      const t=Object.values(g).reduce((a,r)=>a.map((x,i)=>x+r[i]),[0,0,0,0]);console.log(`${d}: ${t[0]} ข้อ · ยังไม่เข้ากฎ ${t[1]} (รวม 5 ช่องสั้น ${t[2]} · ยาว ${t[3]})`);if(a.length>1){for(const s in g)console.log(`   ${s}: ${g[s][0]-g[s][1]}/${g[s][0]} เข้ากฎแล้ว`);console.log('   ถัดไป: '+nx.slice(0,12).join(' · '));}}
    console.log(`รวม ${N-X}/${N} ข้อเข้ากฎแล้ว · เหลือ ${X}`);process.exit(0);}
  const old=load();
  if(a[0]==='--keep'){const [,d,...ks]=a,B=bank(d);for(const k of ks){const hit=B.filter(x=>x[0]===k);if(!hit.length)throw new Error('ไม่พบ '+k);for(const [,q,kd] of hit){if(!old.has(known(q)))throw new Error(k+' ไม่ใช่ข้อเก่าที่ยกเว้น — ต้องเขียนให้ผ่านด่าน');check(q,kd).forEach(x=>old.add(x.id));console.log('คงรูปแบบเดิม: '+k);}}save(old);process.exit(0);}
  const dirs=!a.length||a[0]==='--all'?allDirs():a;let n=0;const bad=[];
  for(const d of dirs)for(const [k,q,kd] of bank(d)){n++;const e=check(q,kd).filter(x=>!old.has(x.id));if(e.length)bad.push(`${d} ${k} → `+e.map(x=>x.f+': '+x.m).join(' · '));}
  if(bad.length){console.log(`❌ ด่านความยาว/ตัวหนา: ${bad.length} ข้อยังไม่เข้ากฎ 29 ธ.ค. 2026 (รวม 5 ช่อง ${RULE.core[0]}–${RULE.core[1]} ตัวอักษร · อ่าน kit78/LENGTH_RULE.md) — แก้ก่อนขึ้นเว็บ`);bad.slice(0,30).forEach(x=>console.log('  '+x));
    console.log('  ผู้ใช้สั่งแก้แค่จุดเล็กในข้อเก่า → node tools/style_gate.js --keep <DIR> "<key>"');process.exit(1);}
  console.log(`✅ ด่านความยาว/ตัวหนา: ข้อใหม่และข้อที่แก้ทุกข้อเข้ากฎ 29 ธ.ค. (ตรวจ ${n} ข้อ)`);
}
