// node kit78/gate_osce.js data_ped/osce_b1.js … → ต้อง OK 0 (สถานี OSCE เขียนเต็ม)
const fs=require('fs'),path=require('path'),vm=require('vm');const E=[];
const cfg=JSON.parse(fs.readFileSync(path.join(__dirname,'..','config.json'),'utf8'));
const T=s=>String(Array.isArray(s)?s.join(' '):s||'').replace(/<[^>]+>/g,'').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/\s+/g,' ').trim();
const BAN=/นอกสไลด์|ถ้าโจทย์|ผู้ป่วยรายนี้|คนไข้รายนี้/;let n=0,m=0;const uid=new Set();
for(const f of process.argv.slice(2)){const QB=[];vm.runInNewContext(fs.readFileSync(f,'utf8'),{QB,console});
 const dir=path.basename(path.dirname(path.resolve(f)));const w=(cfg.wards||[]).find(x=>x.dir===dir)||{};const tp=new Map((w.osceTopics||[]).map(t=>[t.id,t]));
 for(const q of QB){n++;const k=`${q.set}|${q.ro}|${q.orig}`,e=x=>E.push(`${path.basename(f)} ${k}: ${x}`);
  if(uid.has(k))e('orig ซ้ำ');uid.add(k);
  for(const c of['set','ro','file','page','orig','topic','title','stem','gray','notes','interp','trap','mnemonic','opinion'])if(!T(q[c]))e('ขาด '+c);
  const t=tp.get(q.topic);if(!t)e('topic ไม่มีใน config: '+q.topic);else if(!!t.ex!==!!q.ex)e('ex ไม่ตรงกับหัวข้อ');
  if(q.ex&&!T(q.sp))e('มีอาจารย์ต้องมี sp');
  if(/[ก-๙]/.test(T(q.stem))||/[ก-๙]/.test(T(q.title)))e('stem/title ต้องเป็นอังกฤษ');
  for(const i of[].concat(q.img||[],q.kimg||[]))if(!fs.existsSync(path.join(__dirname,'..','img',i+'.jpg')))e('ไม่มีรูป '+i);
  const L={interp:[60,400],trap:[110,480],opinion:[100,480],mnemonic:[10,220]};for(const c in L){const l=T(q[c]).length;if(l<L[c][0]||l>L[c][1])e(`${c} ยาว ${l} (${L[c]})`);}
  if(!Array.isArray(q.summary)||q.summary.length<5||q.summary.length>7)e('summary 5–7 bullet');else{const l=T(q.summary).length;if(l<450||l>1100)e(`summary ยาว ${l} (450–1100)`);}
  if(!Array.isArray(q.variants)||q.variants.length!==4||q.variants.some(v=>!/→/.test(v)))e('variants 4 ข้อ มี →');
  const S=(q.parts||[]).flatMap(p=>p.subs||[]);if(!S.length)e('ไม่มีข้อย่อย');
  S.forEach((s,i)=>{m++;const x=y=>e(`ข้อย่อย ${i+1}: ${y}`);if(/[ก-๙]/.test(T(s.q)))x('q ต้องเป็นอังกฤษ');if(!(s.marks>0))x('marks');
   if(T(s.ans).length<40)x('ans สั้น');if(T(s.exp).length<200)x(`exp ${T(s.exp).length} (≥200)`);if(T(s.rubric).length<30)x('rubric สั้น');if(!/<b>/.test(s.ans+''))x('ans ไม่มีตัวหนา');
   if(!Array.isArray(s.points)||!s.points.length)x('ไม่มี pts');if(!(s.crit||[]).length)x('ไม่มี CR');
   (s.kw||[]).forEach((a,j)=>{const chk=z=>{if(!z.length)x(`pts ${j+1} ไม่มี regex`);z.forEach(r=>{try{new RegExp(r,'i')}catch(_){x('regex เสีย '+r)}})};Array.isArray(a[0])?a.forEach(chk):chk(a);});
   if(q.ex&&q.topic==='proc'&&s.points.length<8&&i===0)x('หัตถการต้อง ≥ 8 pts');});
  if(q.ex&&T(S.map(s=>s.ans)).length<700)e('สถานีมีอาจารย์: ans รวม ≥700');
  const all=JSON.stringify(q);const b=all.match(BAN);if(b)e('คำต้องห้าม '+b[0]);if(/<(?!\/?(b|i|u|p|br|ul|ol|li|sup|sub|small|table|tr|td|th|div|span|details|summary)\b)/.test(all))e('ใช้ &lt; แทน <');
 }}
console.log(E.join('\n')||'OK',E.length);console.log(n,'สถานี',m,'ข้อย่อย');process.exit(E.length?1:0);
