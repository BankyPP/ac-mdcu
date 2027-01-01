// node parts/io_obgyn/add_doc.js <meta.json> <pages.json…> — เพิ่ม/แทน doc ใน data_obgyn/io.js + resources.js (เรียงตามรหัส)
const fs=require('fs');global.W={};
const rd=f=>fs.readFileSync('data_obgyn/'+f,'utf8');const io=rd('io.js'),rs=rd('resources.js');eval(io);eval(rs);
const [m,...ps]=process.argv.slice(2);const M=JSON.parse(fs.readFileSync(m));
const pages=ps.flatMap(p=>JSON.parse(fs.readFileSync(p)));
const legend=M.doc.legend||W.IO.docs[0].legend;const d={code:M.doc.code,kind:'R',types:M.doc.types,title:M.doc.title,src:M.doc.src,upd:M.doc.upd,legend,pages};
const by=(a,b)=>a.code<b.code?-1:1;
W.IO.docs=W.IO.docs.filter(x=>x.code!==d.code).concat(d).sort(by);
W.RES=W.RES.filter(x=>x.code!==d.code).concat(M.res).sort(by);
const cm=s=>s.slice(0,s.indexOf('*/')+2);
fs.writeFileSync('data_obgyn/io.js',cm(io)+'\nW.IO='+JSON.stringify(W.IO,null,0).replace(/\{"id":/g,'\n{"id":')+';\n');
fs.writeFileSync('data_obgyn/resources.js',cm(rs)+'\nW.RES='+JSON.stringify(W.RES,null,0).replace(/\{"code":/g,'\n{"code":')+';\n');
console.log(W.IO.docs.map(x=>x.code+':'+x.pages.length).join(' '),'| RES',W.RES.map(x=>x.code).join(' '));
