// node kit78/boldfix/keep.js <DIR>  — หลัง bf.py apply: ข้อเก่าที่ผู้ใช้สั่งแก้แค่ตัวหนา (26 ธ.ค. 2026) ยังยาวเกินเพดานใหม่ → เรียก style_gate --keep ให้
// ใช้ได้เฉพาะช่องที่ไม่ผ่านเพราะ "ความยาว" เท่านั้น · ถ้าขาดตัวหนาแม้ช่องเดียวจะหยุด
const path=require('path'),fs=require('fs'),{execFileSync}=require('child_process');const R=path.join(__dirname,'../..'),d=process.argv[2];
process.env.DIR=d;const {check}=require(R+'/tools/style_gate.js');const {QB}=require(R+'/tools/load.js')();
const b=fs.readFileSync(R+'/tools/style_old.bin'),old=new Set();for(let i=0;i+4<=b.length;i+=4)old.add(b.readUInt32BE(i));
const ks=new Set(),bad=[];for(const q of QB){const k=q.set+'|'+(q.ro||'')+'|'+q.orig,e=check(q,'ac').filter(x=>!old.has(x.id));if(!e.length)continue;
  const m=e.filter(x=>/ตัวหนา|หนาทั้ง/.test(x.m));if(m.length)bad.push(k+' → '+m.map(x=>x.f+': '+x.m).join(' · '));else ks.add(k);}
if(bad.length){console.log('❌ ตัวหนายังไม่ครบ '+bad.length);bad.slice(0,20).forEach(x=>console.log('  '+x));process.exit(1);}
if(ks.size)execFileSync('node',[R+'/tools/style_gate.js','--keep',d,...ks],{stdio:['ignore','ignore','inherit'],maxBuffer:1e9});console.log('คงความยาวเดิม '+ks.size+' ข้อ');
