// ด่านรูปแบบเฉลย (ผู้ใช้สั่ง 26 ธ.ค. 2026: "ให้นี่เป็นตัวอย่างแบบแน่นอน ผมไม่ต้องมาบอกอีก แต่เรื่อง bold ก็อย่าลืมด้วย")
// ตัวอย่างหลัก = kit78/EXAMPLE_MAIN.json (Subspe 78 RoB ข้อ 2) · ตรวจ MCQ ข้อสอบเก่า + Unit round ทุกวอร์ดทุกเว็บ ไม่ว่าจะเขียนผ่านแพตช์หรือลงไฟล์ data ตรง ๆ
//   build_site.py และ explain_build.py เรียกเอง → ไม่ผ่าน = build หยุด ขึ้นเว็บไม่ได้
// node tools/style_gate.js --all | <DIR> …            ตรวจ
// node tools/style_gate.js --keep <DIR> "<key>" …     แก้จุดเล็ก ๆ ในข้อ "เก่า" โดยไม่ต้องทำทั้งช่องใหม่ (ข้อใหม่ใช้ไม่ได้ · ใช้เฉพาะเมื่อผู้ใช้สั่งแก้แค่จุดนั้น)
// ข้อความเดิมก่อน 26 ธ.ค. 2026 ที่ไม่ตรง ถูกจำไว้ใน tools/style_old.bin (hash ต่อช่อง) → ไม่บล็อก · ข้อความใหม่ทุกช่องต้องผ่าน · ห้ามเติมไฟล์นี้เพื่อให้ข้อใหม่ผ่าน
const fs=require('fs'),path=require('path'),crypto=require('crypto');const R=path.join(__dirname,'..'),BIN=path.join(__dirname,'style_old.bin');
const T=x=>String(x||'').replace(/<[^>]+>/g,'').replace(/&gt;/g,'>').replace(/&lt;/g,'<').replace(/&amp;/g,'&').replace(/\s+/g,' ').trim();
const LIM={   // [ต่ำสุด, สูงสุด] ตัวอักษรไม่นับแท็ก · เป้าจริงอยู่ใน kit78/BRIEF_WRITE.md หัวข้อ 🎯
  ac:{interp:[120,200],why:[350,600],wrong:[110,240],trap:[130,230],summary:[550,950,5,7],opinion:[120,260],variants:[300,420,4,4],total:3200},
  unit:{interp:[100,200],why:[350,750],wrong:[110,240],trap:[100,230],summary:[350,950,5,7],opinion:[150,260],variants:[240,420,3,4],total:3400}};
const boldLen=x=>(String(x).match(/<b>[\s\S]*?<\/b>/g)||[]).map(T).join('').length;
const h=s=>crypto.createHash('md5').update(s).digest().readUInt32BE(0);
const js=v=>typeof v==='string'?v:JSON.stringify(v===undefined?'':v);
// คืน [{f, m, id}] · id = hash ของข้อความช่องนั้น
function check(q,kind){
  const L=LIM[kind],out=[],bad=(f,v,m)=>{if(m.length)out.push({f,m:m.join(', '),id:h(f+'\u0001'+js(v)+(T(js(v)).length<60?'\u0001'+T(q.stem):''))});};   /* ช่องว่าง/สั้นมาก: ผูกกับโจทย์ ไม่ให้ข้อใหม่ที่เว้นว่างหลุดด่าน */
  let tot=0;
  for(const f of ['interp','why','trap','opinion']){const n=T(q[f]).length,m=[];tot+=n;
    if(n<L[f][0])m.push(`สั้น ${n}<${L[f][0]}`);if(n>L[f][1])m.push(`ยาว ${n}>${L[f][1]}`);
    if(!/<b>/.test(q[f]||''))m.push('ไม่มีตัวหนา');else if(boldLen(q[f])>.9*n)m.push('หนาทั้งช่อง');bad(f,q[f],m);}
  const w=q.wrong||{},wm=[],need=Math.max(0,(q.opts||[]).length-1);if(Object.keys(w).length<need)wm.push(`มี ${Object.keys(w).length}/${need} ช้อย`);
  for(const [c,x] of Object.entries(w)){const n=T(x).length;tot+=n;if(n<L.wrong[0])wm.push(`${c} สั้น ${n}<${L.wrong[0]}`);if(n>L.wrong[1])wm.push(`${c} ยาว ${n}>${L.wrong[1]}`);
    if(!/<b>/.test(x||''))wm.push(c+' ไม่มีตัวหนา');else if(boldLen(x)>.9*n)wm.push(c+' หนาทั้งช้อย');}
  bad('wrong',w,wm);
  for(const f of ['summary','variants']){const a=(q[f]||[]).map(js),n=a.map(T).join('').length,m=[];tot+=n;
    if(a.length<L[f][2]||a.length>L[f][3])m.push(`${a.length} บรรทัด (ต้อง ${L[f][2]}–${L[f][3]})`);
    if(n<L[f][0])m.push(`รวมสั้น ${n}<${L[f][0]}`);if(n>L[f][1])m.push(`รวมยาว ${n}>${L[f][1]}`);
    const nb=a.map((x,i)=>/<b>/.test(x)?0:i+1).filter(Boolean);if(nb.length)m.push(`บรรทัด ${nb.join(',')} ไม่มีตัวหนา`);bad(f,q[f],m);}
  if(tot>L.total)out.push({f:'ทั้งข้อ',m:`ยาว ${tot}>${L.total}`,id:h('TOT\u0001'+T(q.stem))});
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
const known=q=>h('OLD\u0001'+T(q.stem));   // ข้อเก่าที่มีอยู่ก่อนตั้งด่าน
module.exports={check,LIM,T};
if(require.main===module){
  const a=process.argv.slice(2);
  if(a[0]==='--init'){if(fs.existsSync(BIN))throw new Error('ตั้งไปแล้ว 26 ธ.ค. 2026 ห้ามตั้งใหม่ (จะทำให้ข้อใหม่ที่ไม่ผ่านหลุดด่าน)');const s=new Set();let n=0,q0=0;for(const d of allDirs())for(const [,q,k] of bank(d)){q0++;const e=check(q,k);if(e.length){n++;s.add(known(q));e.forEach(x=>s.add(x.id));}}save(s);console.log(`จำข้อความเดิม ${s.size} รายการ · ${n}/${q0} ข้อ`);process.exit(0);}
  const old=load();
  if(a[0]==='--keep'){const [,d,...ks]=a,B=bank(d);for(const k of ks){const hit=B.filter(x=>x[0]===k);if(!hit.length)throw new Error('ไม่พบ '+k);for(const [,q,kd] of hit){if(!old.has(known(q)))throw new Error(k+' ไม่ใช่ข้อเก่าที่ยกเว้น — ต้องเขียนให้ผ่านด่าน');check(q,kd).forEach(x=>old.add(x.id));console.log('คงรูปแบบเดิม: '+k);}}save(old);process.exit(0);}
  const dirs=!a.length||a[0]==='--all'?allDirs():a;let n=0;const bad=[];
  for(const d of dirs)for(const [k,q,kd] of bank(d)){n++;const e=check(q,kd).filter(x=>!old.has(x.id));if(e.length)bad.push(`${d} ${k} → `+e.map(x=>x.f+': '+x.m).join(' · '));}
  if(bad.length){console.log(`❌ ด่านรูปแบบเฉลย: ${bad.length} ข้อความยาวหรือตัวหนาไม่ตรงตัวอย่างหลัก (kit78/EXAMPLE_MAIN.json · เกณฑ์ใน kit78/BRIEF_WRITE.md) — แก้ก่อนขึ้นเว็บ`);bad.slice(0,30).forEach(x=>console.log('  '+x));
    console.log('  ผู้ใช้สั่งแก้แค่จุดเล็กในข้อเก่า → node tools/style_gate.js --keep <DIR> "<key>"');process.exit(1);}
  console.log(`✅ ด่านรูปแบบเฉลย: ข้อความใหม่ทุกช่องตรงตัวอย่างหลัก (ตรวจ ${n} ข้อ)`);
}
