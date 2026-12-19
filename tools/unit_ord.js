/* node tools/unit_ord.js <data dir>/unit_<L>.js [...]  → website number (U1, U2, … = slide order) ↔ file number n, with the pages read from src
   uses the same uSlideOrd as the site (site/app.js between UORD markers) — Unit questions show U = slide order since 19 Dec 2026; n / uid in the file never change */
const fs=require("fs"),path=require("path");
const app=fs.readFileSync(path.join(__dirname,"..","site","app.js"),"utf8"),m=/\/\*UORD>\*\/([\s\S]*?)\/\*<UORD\*\//.exec(app);
const F={};new Function("F",m[1]+";F.ord=uSlideOrd;F.pages=uPages;")(F);
const uOrdSrc=/function uOrdOf[\s\S]*?\n  return uSlideOrd\(Q\)\.map\(i=>Q\[i\]\);\}/.exec(app)[0];new Function("F",m[1]+uOrdSrc+";F.of=uOrdOf;")(F);
for(const f of process.argv.slice(2)){const W={UNIT:[]};new Function("W",fs.readFileSync(f,"utf8"))(W);
  for(const L of W.UNIT){if(!(L.QB||[]).length){console.log(L.id,"— ไม่มีโจทย์");continue;}
    console.log(`# ${L.id} ${L.title||""} (${L.QB.length} ข้อ)  เว็บ U → ไฟล์ n · หน้า`);
    F.of(L).forEach((q,k)=>{const i=L.QB.indexOf(q);console.log(`U${k+1}\tn${q.n||i+1}\t${F.pages(q.src).map(x=>(x.f?x.f+" ":"")+"p"+x.p.join(",")).join(" + ")}`);});}}
