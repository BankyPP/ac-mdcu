// node tools/station_case_dump.js <DIR> [OUT] → ข้อ MEQ/OSCE ทุกข้อในสภาพที่เว็บเห็นก่อนชั้น station_case (รวม fix, เฉลยท้ายข้อ, imgstem) · key = set|ro|orig (ซ้ำ → #2 ตามลำดับ · จาก meq_b ขึ้นต้น "MEQ:") แบบเดียวกับ kit78/dump_st.js
const fs=require('fs'),path=require('path'),vm=require('vm');const R=path.join(__dirname,'..'),D=process.argv[2]||'data_subspe',OUT=process.argv[3]||'/tmp/sc_'+D.replace(/\W+/g,'_')+'.json';
const dir=path.join(R,D),L=fs.readdirSync(dir),num=f=>parseInt((f.match(/\d+/g)||['0']).pop());const W={QB:[],MQ:[],OS:[],OSU:[],UNIT:[]};
const run=(f,c)=>vm.runInNewContext('(function(){'+fs.readFileSync(path.join(dir,f),'utf8')+'\n})()',Object.assign({console},c));
const all=(re,a)=>L.filter(f=>re.test(f)).sort((x,y)=>num(x)-num(y)).forEach(f=>run(f,{QB:W[a]})),one=(f,c)=>{if(L.includes(f))run(f,c);};
all(/^data_b\d+\.js$/,'QB');one('fixes.js',{QB:W.QB});L.filter(f=>/^unit_.*\.js$/.test(f)).sort().forEach(f=>run(f,{W}));
all(/^meq_b\d+\.js$/,'MQ');['meq_fixes.js','meq_opinions.js','meq_explain.js'].forEach(f=>one(f,{QB:W.MQ}));
all(/^osce_b\d+\.js$/,'OS');['osce_opinions.js','osce_explain.js'].forEach(f=>one(f,{QB:W.OS}));
L.filter(f=>/^osu_.*\.js$/.test(f)).sort().forEach(f=>run(f,{QB:W.OSU}));one('explain.js',{QB:W.QB});one('kimg.js',{W});one('imgstem.js',{W});one('notes.js',{W});
const out={};for(const [a,p] of [['OS',''],['MQ','MEQ:']]){const n={};for(const q of W[a]){if(q.notice)continue;const b=q.set+'|'+(q.ro||'')+'|'+q.orig;n[b]=(n[b]||0)+1;out[p+(n[b]>1?b+'#'+n[b]:b)]=q;}}
fs.writeFileSync(OUT,JSON.stringify(out));console.log(Object.keys(out).length,'ข้อ →',OUT);
