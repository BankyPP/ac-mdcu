// node kit78/gate_io.js R01_X.json … → ต้อง OK 0
const fs=require('fs'),path=require('path');const E=[];let n=0;
const TP=new Set(["Preterm labor & PROM","Hypertensive disorders in pregnancy","Multifetal gestation & amniotic fluid","Antepartum hemorrhage","Dysmenorrhea, endometriosis & pelvic pain","Infertility","Ovarian & adnexal mass","Cervical neoplasia & screening","Vaginitis, STI & PID","Sexual assault & sexual health","Postterm & induction of labor","Puberty, amenorrhea & menopause","Procedure","Counseling","History taking","Physical examination","Growth & Development","Microscope","Imaging","EKG","Dysmorphic feature","Spot diagnosis","Written case",
// OB-GYN MDCU (1 ม.ค. 2027): หัวข้อ OSCE + topic ของ MCQ
"Anemia & thalassemia in pregnancy", "Antenatal care & prenatal diagnosis", "Contraception & abortion", "Counseling", "EFM & labor record", "Early pregnancy loss & ectopic pregnancy", "Fetal surveillance & FGR", "Gestational trophoblastic disease", "History taking", "Infections in pregnancy", "Medical diseases in pregnancy", "Neonate & lactation", "Normal & abnormal labor", "Physical examination", "Puerperium & postpartum hemorrhage", "Spot diagnosis", "Uterine & endometrial disease"]);
for(const f of process.argv.slice(2))for(const p of JSON.parse(fs.readFileSync(f,'utf8'))){n++;const e=x=>E.push(p.id+': '+x);
 if(!/^R\d\d-[A-Z0-9]+$/.test(p.id))e('id');for(const k of['title','html','upd'])if(!p[k])e('ขาด '+k);
 (p.topics||[]).forEach(t=>TP.has(t)||e('topic '+t));if(!(p.topics||[]).length)e('ไม่มี topic');
 const h=p.html;if(h.length<3000||h.length>16000)e('html ยาว '+h.length);if(!h.startsWith('<div class="iointro">'))e('ต้องขึ้นต้น iointro');
 for(const m of h.matchAll(/\{\{IMG:([^}]+)\}\}/g))if(!fs.existsSync(path.join(__dirname,'..','img',m[1]+'.jpg')))e('ไม่มีรูป '+m[1]);
 for(const m of h.matchAll(/\{\{R:(\d+)\}\}/g))if(!(p.refs||[])[m[1]-1])e('ref '+m[1]);
 for(const t of['div','ul','ol','li','table','tr','td','th','span','b','p','u','i']){const a=(h.match(new RegExp('<'+t+'(?=[\\s>])','g'))||[]).length,b=(h.match(new RegExp('</'+t+'>','g'))||[]).length;if(a!==b)e(`<${t}> ${a}/${b}`);}
 if(/<(?![\/a-zA-Z!])/.test(h))e('ใช้ &lt; แทน <');if(!/class="ref"/.test(h))e('ไม่มีเลขหน้า');if(!/🎯/.test(h))e('ไม่มีกล่อง 🎯 ตอบสอบ');}
console.log(E.join('\n')||'OK',E.length);console.log(n,'หน้า');process.exit(E.length?1:0);
