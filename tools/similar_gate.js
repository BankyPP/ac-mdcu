// ด่านข้อคล้าย (ผู้ใช้สั่ง 26 ธ.ค. 2026: "เรื่องข้อคล้ายกับ parallel quiz ให้มีทุกข้อ ทวทว ตั้งแต่แรกเลย") — build_site.py เรียกเอง
// ข้อสอบเก่าทุกข้อ (MCQ/MEQ/OSCE ทุกวอร์ด MDCU+SI) ต้องผ่านการเทียบหาข้อคล้ายก่อนขึ้นเว็บ: อยู่ในกลุ่ม dups.js / mdups.js หรือถูกบันทึกว่าเทียบแล้วไม่มีข้อคล้ายจริง (tools/similar_none.bin)
// มีลิงก์แล้ว Parallel Quiz ใช้ได้เอง ไม่ต้องทำอะไรเพิ่ม · เกณฑ์ "คล้าย" = โจทย์เดียวกัน หรือโรคเดียวกัน + ถามเรื่องเดียวกัน (project doc kit/ข้อคล้าย-และ-Parallel-Quiz.md)
// node tools/similar_gate.js                                  ตรวจทุกวอร์ด
// node tools/similar_gate.js --list <DIR>                      พิมพ์ข้อที่ยังไม่ได้เทียบ
// node tools/similar_gate.js --none <DIR> "<key หรือ uid>" …    บันทึกว่าอ่านเทียบกับทุกปีในวอร์ดแล้ว ไม่มีข้อคล้ายจริง (ห้ามใช้เพื่อข้ามการเทียบ)
const fs=require('fs'),path=require('path'),vm=require('vm'),crypto=require('crypto');const R=path.join(__dirname,'..');process.chdir(R);const BIN='tools/similar_none.bin',num=f=>+f.replace(/\D/g,'');
const h=s=>crypto.createHash('md5').update(s).digest().readUInt32BE(0);
const dirs=[...fs.readdirSync('.').filter(d=>/^data(_|$)/.test(d)),...fs.readdirSync('.').filter(d=>fs.existsSync(d+'/config.json')).flatMap(i=>fs.readdirSync(i).filter(d=>/^data(_|$)/.test(d)).map(d=>i+'/'+d))].filter(d=>fs.statSync(d).isDirectory());
function bank(d){   // [[id, linked, ชื่อ]]
  const ls=fs.readdirSync(d),W={},out=[];for(const f of ['dups.js','mdups.js'])if(ls.includes(f))new Function('W',fs.readFileSync(d+'/'+f,'utf8'))(W);
  if(ls.some(f=>/^data_b\d+\.js$/.test(f))){process.env.DIR=d;const {QB}=require('./load.js')(),K=QB.map(q=>q.set+'|'+q.ro+'|'+q.orig),S=new Set(K),L=new Set();(W.DUP||[]).forEach(g=>{const a=g.filter(k=>S.has(k));if(a.length>1)a.forEach(k=>L.add(k));});QB.forEach((q,i)=>out.push([K[i],L.has(K[i]),'MCQ']));}
  const M=[];for(const [k,p] of [['meq','MQ'],['osce','OS']]){const QB=[],s={};ls.filter(f=>new RegExp('^'+k+'_b\\d+\\.js$').test(f)).sort((a,b)=>num(a)-num(b)).forEach(f=>vm.runInNewContext(fs.readFileSync(d+'/'+f,'utf8'),{QB,console}));
    for(const q of QB){if(q.notice)continue;let u=q.ukey||[p,q.set,q.file,q.page,q.orig].join('|');if(s[u])u+='#'+(++s[u]);else s[u]=1;M.push([u,k.toUpperCase()]);}}
  const S=new Set(M.map(x=>x[0])),L=new Set();(W.MDUP||[]).forEach(g=>{const a=g.filter(u=>S.has(u));if(a.length>1)a.forEach(u=>L.add(u));});M.forEach(([u,t])=>out.push([u,L.has(u),t]));return out;}
const load=()=>{const s=new Set();if(fs.existsSync(BIN)){const b=fs.readFileSync(BIN);for(let i=0;i+4<=b.length;i+=4)s.add(b.readUInt32BE(i));}return s;},save=s=>{const a=[...s].sort((x,y)=>x-y),b=Buffer.alloc(a.length*4);a.forEach((x,i)=>b.writeUInt32BE(x,i*4));fs.writeFileSync(BIN,b);};
const id=(d,k)=>h(d+'\u0001'+k),a=process.argv.slice(2),none=load();
if(a[0]==='--init'){if(fs.existsSync(BIN))throw new Error('ตั้งไปแล้ว 26 ธ.ค. 2026');for(const d of dirs){const B=bank(d),n=B.filter(x=>!x[1]);n.forEach(x=>none.add(id(d,x[0])));const t={};B.forEach(x=>{t[x[2]]=t[x[2]]||[0,0];t[x[2]][1]++;if(x[1])t[x[2]][0]++;});if(B.length)console.log(d,Object.entries(t).map(([k,v])=>k+' '+v.join('/')).join(' · '));}save(none);process.exit(0);}
if(a[0]==='--none'){const B=new Set(bank(a[1]).map(x=>x[0]));for(const k of a.slice(2)){if(!B.has(k))throw new Error('ไม่พบ '+k);none.add(id(a[1],k));}save(none);console.log('บันทึก',a.length-2,'ข้อ');process.exit(0);}
const miss=[];let n=0;for(const d of a[0]==='--list'?[a[1]]:dirs)for(const [k,l,t] of bank(d)){n++;if(!l&&!none.has(id(d,k)))miss.push(d+' '+t+' '+k);}
if(a[0]==='--list'){console.log(miss.join('\n'));process.exit(0);}
if(miss.length){console.log(`❌ ด่านข้อคล้าย: ${miss.length} ข้อใหม่ยังไม่ได้เทียบหาข้อคล้ายกับทุกปีในวอร์ด — ใส่กลุ่มใน dups.js (MCQ) / mdups.js (MEQ, OSCE) หรือถ้าไม่มีจริงใช้ --none`);miss.slice(0,30).forEach(x=>console.log('  '+x));process.exit(1);}
console.log(`✅ ด่านข้อคล้าย: เทียบแล้วครบ ${n} ข้อ`);
