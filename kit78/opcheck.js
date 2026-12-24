// ความเห็นต้องไปทางเดียวกับคำตอบที่โชว์ (ผู้ใช้สั่ง 24 ธ.ค. 2026: มั่นใจช้อยไหนมากกว่าให้ใส่ช้อยนั้น)
// ใช้: node kit78/opcheck.js <dump.json> → ต้อง bad 0
const d=require(require('path').resolve(process.argv[2]));let n=0;
for(const k in d){const q=d[k],a='ABCDEFGH'[q.ans],o=(q.opinion||'').replace(/<[^>]+>/g,'');
 const lean=[...o.matchAll(/(?:เอนไป(?:ทาง)?|ควรตอบ|ควรเป็น|สนับสนุน|น่าจะตอบ)\s*(?:ช้อย|ข้อ)?\s*([A-H])(?![A-Za-z])/g)].map(m=>m[1]).filter(x=>x!==a);
 const par=[...o.matchAll(/(?:เอนไป|ควรตอบ|ควรเป็น)[^—.·]{0,40}\(([A-H])\)/g)].map(m=>m[1]).filter(x=>x!==a);
 if(new RegExp('(?:เลือก|ตอบ|สนับสนุน)\\s*(?:ช้อย|ข้อ)?\\s*'+a+'(?![A-Za-z])').test(o)&&!/ไม่เห็นด้วย(?:เต็มที่)?กับ(?:คำตอบ)?เว็บ/.test(o))continue;
 if(/ไม่เห็นด้วย(?:เต็มที่)?กับ(?:คำตอบ)?เว็บ/.test(o)||lean.length||par.length){n++;console.log(k,'WEB',a,'|',o.slice(0,220))}}
console.log('bad',n);
