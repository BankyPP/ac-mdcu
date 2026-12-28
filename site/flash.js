/* ---------- Teaching round › Flashcard ----------
   Look = the "Bug → Drug Drill" artifact 1:1 (Flashcards · Quiz 4 ตัวเลือก · Match, group chips, จำได้ meter).
   Decks live in site/flash_data.js (FLASH); a deck shows in the wards listed in deck.wards on its institution's site.
   The front of a card is a picture only; the answer is the name only. Progress stays in this browser (localStorage).
   Rich decks (D.qz, user 27 Dec 2026 — made by parts/flash/subspe_tools.py): card.k = list of pictures (one per source file) or card.q = text clue when the files have no picture ·
   back = n + al (other names) + rows (suture properties) + u (uses) + t (what to look for) · quiz asks one of D.qz at random (f: n name · u uses · c properties · m generic);
   cards with the same card.fam never stand against each other in a "uses" question, cards with the same card.am in any question (their pictures look alike) */
function flashDecks(wid){return (typeof FLASH==="undefined"?[]:FLASH).filter(d=>(d.inst||"mdcu")===INST.id&&(d.wards||[]).includes(wid||ward));}
const FD_CSS=`
.fdr{--bg:#f5f3f8;--surface:#ffffff;--surface-2:#eeeaf4;--ink:#1e1830;--muted:#6a6380;--line:#dcd6e6;
  --violet:#5a2d91;--violet-soft:#ece3f7;--safranin:#c0306a;--safranin-soft:#fbe4ee;
  --good:#1f7a4d;--good-soft:#dff3e8;--bad:#b4232c;--bad-soft:#fbe3e4;
  --g0:#5a2d91;--g1:#c0306a;--g2:#d0582f;--g3:#5d7a1f;--g4:#3d4f6b;--g5:#0f7d7a;
  --shadow:0 1px 2px rgba(30,24,48,.06),0 8px 24px rgba(30,24,48,.08);
  --f-display:"Bricolage Grotesque","IBM Plex Sans Thai",system-ui,sans-serif;
  --f-body:"IBM Plex Sans Thai",system-ui,-apple-system,"Segoe UI",sans-serif;
  --f-mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .fdr{
  --bg:#13101b;--surface:#1d1828;--surface-2:#262035;--ink:#efeaf7;--muted:#a59db8;--line:#352d47;
  --violet:#b48cf0;--violet-soft:#2e2343;--safranin:#f07aa6;--safranin-soft:#3a1f2c;
  --good:#5fd39a;--good-soft:#163527;--bad:#ff7d84;--bad-soft:#3d1a1e;
  --g0:#b48cf0;--g1:#f07aa6;--g2:#f0956c;--g3:#a9c95e;--g4:#9fb3d6;--g5:#4fd1c9;
  --shadow:0 1px 2px rgba(0,0,0,.3),0 8px 28px rgba(0,0,0,.35);color-scheme:dark}}
:root[data-theme="dark"] .fdr{
  --bg:#13101b;--surface:#1d1828;--surface-2:#262035;--ink:#efeaf7;--muted:#a59db8;--line:#352d47;
  --violet:#b48cf0;--violet-soft:#2e2343;--safranin:#f07aa6;--safranin-soft:#3a1f2c;
  --good:#5fd39a;--good-soft:#163527;--bad:#ff7d84;--bad-soft:#3d1a1e;
  --g0:#b48cf0;--g1:#f07aa6;--g2:#f0956c;--g3:#a9c95e;--g4:#9fb3d6;--g5:#4fd1c9;
  --shadow:0 1px 2px rgba(0,0,0,.3),0 8px 28px rgba(0,0,0,.35);color-scheme:dark}
.fdr{background:var(--bg);color:var(--ink);font-family:var(--f-body);font-size:15px;line-height:1.5;border-radius:18px;padding:0 16px;margin:0 -4px}
.fdr *{box-sizing:border-box}
.fdr .fd-wrap{max-width:860px;margin:0 auto;padding-block:20px 40px;display:flex;flex-direction:column;gap:16px}
.fdr button{font:inherit;color:inherit;cursor:pointer;text-transform:none;letter-spacing:normal;min-height:0;width:auto}
.fdr button:focus-visible{outline:2px solid var(--violet);outline-offset:2px}
.fdr .fd-back{font-size:13px;color:var(--muted);text-decoration:underline;text-underline-offset:3px;width:fit-content}
.fdr .fd-head{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:12px}
.fdr .fd-brand h1{font-family:var(--f-display);font-weight:800;font-size:clamp(26px,5vw,34px);line-height:1.05;margin:0;letter-spacing:-.01em;text-wrap:balance;color:var(--ink)}
.fdr .fd-brand h1 .arrow{color:var(--safranin)}
.fdr .fd-brand p{margin:4px 0 0;color:var(--muted);font-size:13px}
.fdr .fd-tally{font-family:var(--f-mono);font-size:12.5px;color:var(--muted);display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.fdr .fd-tally b{color:var(--ink);font-weight:500}
.fdr .fd-meter{width:120px;height:6px;border-radius:3px;background:var(--surface-2);overflow:hidden}
.fdr .fd-meter i{display:block;height:100%;background:linear-gradient(90deg,var(--violet),var(--safranin));width:0;transition:width .3s}
.fdr .fd-tabs{display:flex;gap:4px;background:var(--surface-2);padding:4px;border-radius:12px;width:fit-content;max-width:100%;flex-wrap:wrap;border:0;margin:0}
.fdr .fd-tabs button{border:0;background:transparent;padding:7px 14px;border-radius:9px;font-weight:600;font-size:14px;color:var(--muted)}
.fdr .fd-tabs button[aria-selected="true"]{background:var(--surface);color:var(--ink);box-shadow:var(--shadow)}
.fdr .fd-filters{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.fdr .fd-chip{display:inline-flex;align-items:center;gap:7px;border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:5px 11px 5px 9px;font-size:13px;user-select:none}
.fdr .fd-chip .dot{width:9px;height:9px;border-radius:50%;background:var(--c)}
.fdr .fd-chip .n{font-family:var(--f-mono);font-size:11.5px;color:var(--muted)}
.fdr .fd-chip[aria-pressed="false"]{opacity:.45}
.fdr .fd-chip[aria-pressed="false"] .dot{background:transparent;box-shadow:inset 0 0 0 1.5px var(--c)}
.fdr .fd-opts{display:flex;flex-wrap:wrap;gap:14px;font-size:13px;color:var(--muted);align-items:center}
.fdr .fd-opts label{display:inline-flex;gap:6px;align-items:center;cursor:pointer}
.fdr .fd-link{border:0;background:none;color:var(--muted);text-decoration:underline;text-underline-offset:3px;padding:0;font-size:13px}
.fdr .fd-decks{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}
.fdr .fd-deck{display:flex;flex-direction:column;gap:6px;border-radius:18px;background:var(--surface);box-shadow:var(--shadow);border:1px solid var(--line);border-top:4px solid var(--c);padding:16px 18px;color:var(--ink);text-decoration:none;transition:transform .15s}
.fdr .fd-deck:hover{transform:translateY(-2px);border-color:var(--violet)}
.fdr .fd-deck>b{font-family:var(--f-display);font-weight:800;font-size:22px;line-height:1.15;letter-spacing:-.01em}
.fdr .fd-deck .d{font-size:13px;color:var(--muted)}
.fdr .fd-deck .fd-tally{margin-top:6px}
.fdr .fd-stage{display:flex;flex-direction:column;gap:14px}
.fdr .fd-progress{display:flex;justify-content:space-between;font-family:var(--f-mono);font-size:12.5px;color:var(--muted)}
.fdr .fd-card{position:relative;perspective:1400px;min-height:380px;cursor:pointer;-webkit-tap-highlight-color:transparent}
.fdr .fd-card .face{position:absolute;inset:0;border-radius:18px;background:var(--surface);box-shadow:var(--shadow);border:1px solid var(--line);
  display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:40px 22px 34px;backface-visibility:hidden;-webkit-backface-visibility:hidden;
  transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.fdr .fd-card .back{transform:rotateY(180deg);background:var(--violet-soft)}
.fdr .fd-card.flipped .front{transform:rotateY(-180deg)}
.fdr .fd-card.flipped .back{transform:rotateY(0)}
.fdr .face .fd-tag,.fdr .fd-qcard .fd-tag,.fdr .fd-deck .fd-tag{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--c);font-weight:700;display:flex;gap:6px;align-items:center}
.fdr .face .fd-tag{position:absolute;top:14px;left:16px}
.fdr .face .fd-tag::before,.fdr .fd-qcard .fd-tag::before,.fdr .fd-deck .fd-tag::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--c)}
.fdr .face .side{position:absolute;top:14px;right:16px;font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:600}
.fdr .face .known-badge{position:absolute;bottom:14px;left:16px;font-size:12px;color:var(--good);font-weight:600}
.fdr .fd-pic{display:flex;align-items:center;justify-content:center;max-width:100%;background:#fff;border-radius:12px;padding:8px}
.fdr .fd-pic .spr{display:block;border-radius:6px}
.fdr .fd-pic img{display:block;max-width:100%;max-height:var(--ph,250px);object-fit:contain}
.fdr .drug{font-weight:700;font-size:clamp(22px,4.6vw,34px);line-height:1.25;color:var(--violet);text-wrap:balance;overflow-wrap:anywhere}
.fdr .fd-ask{font-size:13px;color:var(--muted);margin-top:8px}
.fdr .face .fd-hint{position:absolute;bottom:14px;right:16px;font-size:12px;color:var(--muted)}
.fdr .fd-row{display:flex;gap:10px;flex-wrap:wrap}
.fdr .fd-row>*{flex:1 1 160px}
.fdr .fd-btn{border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:12px;padding:12px 14px;font-weight:600;font-size:15px;display:flex;align-items:center;justify-content:center;gap:8px}
.fdr .fd-btn kbd{font-family:var(--f-mono);font-size:11px;border:1px solid var(--line);border-radius:5px;padding:0 5px;color:var(--muted);background:var(--surface-2)}
.fdr .fd-btn.again{color:var(--bad);border-color:color-mix(in srgb,var(--bad) 35%,var(--line))}
.fdr .fd-btn.again:hover{background:var(--bad-soft)}
.fdr .fd-btn.know{color:var(--good);border-color:color-mix(in srgb,var(--good) 35%,var(--line))}
.fdr .fd-btn.know:hover{background:var(--good-soft)}
.fdr .fd-btn.primary{background:var(--violet);color:var(--surface);border-color:var(--violet)}
.fdr .fd-btn.primary kbd{background:transparent;color:inherit;border-color:currentColor;opacity:.7}
.fdr .fd-btn:disabled{opacity:.4;cursor:default}
.fdr .fd-qcard{border-radius:18px;background:var(--surface);box-shadow:var(--shadow);border:1px solid var(--line);padding:22px;display:flex;flex-direction:column;gap:14px;position:relative;align-items:stretch}
.fdr .fd-qcard .fd-pic{align-self:center}
.fdr .fd-choices{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media (max-width:560px){.fdr .fd-choices{grid-template-columns:1fr}}
.fdr .fd-choice{border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:12px;padding:12px 14px;text-align:left;font-size:15px;display:flex;gap:10px;align-items:flex-start;min-width:0}
.fdr .fd-choice:hover:not(:disabled){border-color:var(--violet)}
.fdr .fd-choice .k{font-family:var(--f-mono);font-size:12px;color:var(--muted);border:1px solid var(--line);border-radius:6px;padding:1px 6px;flex-shrink:0;margin-top:2px}
.fdr .fd-choice span.t{min-width:0;overflow-wrap:anywhere}
.fdr .fd-choice.ok{background:var(--good-soft);border-color:var(--good);color:var(--good);font-weight:600}
.fdr .fd-choice.no{background:var(--bad-soft);border-color:var(--bad);color:var(--bad)}
.fdr .fd-choice:disabled{cursor:default}
.fdr .fd-feedback{font-weight:600;min-height:1.5em}
.fdr .fd-feedback.ok{color:var(--good)}.fdr .fd-feedback.no{color:var(--bad)}
.fdr .fd-mgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
@media (max-width:620px){.fdr .fd-mgrid{grid-template-columns:repeat(2,1fr)}}
.fdr .fd-tile{min-height:92px;border-radius:14px;border:1px solid var(--line);background:var(--surface);color:var(--ink);box-shadow:var(--shadow);padding:10px;font-size:14px;line-height:1.3;display:flex;align-items:center;justify-content:center;text-align:center;overflow-wrap:anywhere;min-width:0;transition:transform .15s,opacity .3s,background .2s}
.fdr .fd-tile.bugt{padding:6px}
.fdr .fd-tile.bugt .fd-pic{padding:4px;border-radius:9px}
.fdr .fd-tile.drugt{color:var(--violet);font-weight:600}
.fdr .fd-tile.sel{outline:2px solid var(--safranin);outline-offset:1px;transform:translateY(-2px)}
.fdr .fd-tile.done{opacity:0;pointer-events:none}
.fdr .fd-tile.wrong{animation:fdshake .35s;background:var(--bad-soft)}
@keyframes fdshake{25%{transform:translateX(-4px)}75%{transform:translateX(4px)}}
.fdr .fd-summary{border-radius:18px;background:var(--surface);box-shadow:var(--shadow);border:1px solid var(--line);padding:24px;display:flex;flex-direction:column;gap:14px}
.fdr .fd-summary h2{font-family:var(--f-display);font-weight:800;font-size:28px;margin:0;color:var(--ink)}
.fdr .fd-stats{display:flex;gap:22px;flex-wrap:wrap;font-family:var(--f-mono);font-size:13px;color:var(--muted)}
.fdr .fd-stats b{display:block;font-size:26px;color:var(--ink);font-family:var(--f-display);font-weight:800}
.fdr .fd-missed{border-top:1px solid var(--line);padding-top:10px;display:flex;flex-direction:column;gap:6px;max-height:340px;overflow:auto}
.fdr .fd-missed div{display:flex;gap:10px;justify-content:space-between;align-items:center;font-size:14px;flex-wrap:wrap}
.fdr .fd-missed div b{font-weight:700}
.fdr .fd-missed div span{color:var(--violet);text-align:right}
.fdr .fd-opt{display:flex;flex-direction:column;gap:6px;font-size:13.5px;color:var(--muted)}
.fdr .fd-empty{padding:40px 20px;text-align:center;color:var(--muted)}
.fdr .fd-confirm{display:inline-flex;gap:8px;align-items:center;font-size:13px}
.fdr .fd-confirm button{border:1px solid var(--line);background:var(--surface);border-radius:8px;padding:3px 10px;font-size:13px}
.fdr .fd-confirm button.danger{color:var(--bad);border-color:var(--bad)}
.fdr .fd-foot{font-size:12px;color:var(--muted);border-top:1px solid var(--line);padding-top:12px}
.fdr .fd-card.rich{min-height:480px}.fdr .fd-card.rich.sut{min-height:575px}
.fdr .fd-card.rich .face{padding:42px 18px 36px}
.fdr .fd-card.rich .back{justify-content:flex-start;align-items:stretch;text-align:left;overflow:auto}
.fdr .fd-pics{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;max-width:100%}
.fdr .fd-clue{font-weight:600;font-size:21px;line-height:1.45;color:var(--ink);max-width:22em;text-wrap:balance}
.fdr .fd-bk{display:flex;flex-direction:column;gap:12px;max-width:560px;width:100%;margin:auto}
.fdr .fd-bk .drug{font-size:clamp(22px,4.4vw,30px)}
.fdr .fd-al{font-size:14.5px;color:var(--ink);margin-top:4px;overflow-wrap:anywhere}
.fdr .fd-lb{font-size:12px;font-weight:700;color:var(--safranin);margin-bottom:3px}
.fdr .fd-bk ul{margin:0;padding-left:1.15em}
.fdr .fd-bk li{font-size:16px;line-height:1.5;color:var(--ink);font-weight:500}
.fdr .fd-th{font-size:14px;font-weight:400;color:var(--muted)}
.fdr .fd-also{font-size:14px;line-height:1.45;margin-top:6px;color:var(--ink)}
.fdr .fd-also .fd-th{font-size:13px}
.fdr .fd-stk{font-size:13px;color:var(--muted);margin-top:-6px}
.fdr .fd-stk b{color:var(--ink);font-weight:600}
.fdr .face .stk-badge{position:absolute;bottom:14px;left:16px;font-size:12px;color:var(--muted);font-weight:600}
.fdr .fd-rw{display:grid;grid-template-columns:auto 1fr;gap:4px 14px;font-size:15.5px;color:var(--ink)}
.fdr .fd-rw span{color:var(--muted);font-size:13.5px;padding-top:1px}
.fdr .fd-sw{display:inline-block;width:14px;height:14px;border-radius:50%;border:1px solid rgba(0,0,0,.28);margin-right:5px;vertical-align:-2px}
.fdr .fd-rw b{font-weight:600;overflow-wrap:anywhere}
.fdr .fd-tip{font-size:13.5px;color:var(--muted)}
.fdr .fd-ans{border-top:1px solid var(--line);padding-top:12px}
@media (max-width:430px){.fdr .fd-tabs.four{width:100%;justify-content:space-between;flex-wrap:nowrap;gap:0}.fdr .fd-tabs.four button{padding:7px 7px;font-size:13px;white-space:nowrap}}
.fdr .fd-allcard{display:flex;align-items:center;gap:14px;border-radius:18px;background:linear-gradient(120deg,var(--violet-soft),var(--safranin-soft));border:1px solid var(--line);box-shadow:var(--shadow);padding:14px 18px;color:var(--ink);text-decoration:none;transition:transform .15s}
.fdr .fd-allcard:hover{transform:translateY(-2px);border-color:var(--violet)}
.fdr .fd-allcard svg{flex:none;color:var(--violet)}
.fdr .fd-allcard b{display:block;font-family:var(--f-display);font-weight:800;font-size:20px;line-height:1.2}
.fdr .fd-allcard .d{font-size:13px;color:var(--muted)}
.fdr .fd-allcard .go{margin-left:auto;font-size:20px;color:var(--violet)}
.fdr .fd-find{display:flex;align-items:center;gap:8px;border:1px solid var(--line);background:var(--surface);border-radius:12px;padding:0 12px;color:var(--muted)}
.fdr .fd-find:focus-within{border-color:var(--violet)}
.fdr .fd-find input{flex:1;min-width:0;border:0!important;outline:0;background:none!important;box-shadow:none!important;color:var(--ink);font:inherit;font-size:16px;padding:10px 0;margin:0}
.fdr .fd-sec{border:1px solid var(--line);border-radius:18px;background:var(--surface);box-shadow:var(--shadow);overflow:hidden}
.fdr .fd-sec>header{display:flex;align-items:center;gap:9px;padding:11px 16px;background:color-mix(in srgb,var(--c) 13%,var(--surface));border-bottom:1px solid var(--line);border-left:5px solid var(--c)}
.fdr .fd-sec>header b{font-weight:700;font-size:16.5px;line-height:1.3;color:var(--c)}
.fdr .fd-sec>header span{margin-left:auto;flex:none;font-family:var(--f-mono);font-size:12px;color:var(--muted)}
.fdr .fd-tr{display:grid;grid-template-columns:122px minmax(0,1fr);content-visibility:auto;contain-intrinsic-size:auto 190px}
.fdr .fd-tr+.fd-tr{border-top:1px solid var(--line)}
.fdr .fd-tr>.l{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:10px 8px;border:0;border-right:1px solid var(--line);border-radius:0;background:var(--surface-2);min-width:0;text-align:center}
.fdr .fd-tr>.l .fd-pic{padding:5px;border-radius:9px}
.fdr .fd-tr>.l .q{font-size:12.5px;line-height:1.45;color:var(--muted)}
.fdr .fd-tr>.r{padding:12px 14px;min-width:0;display:grid;gap:7px;align-content:center}
.fdr .fd-nm{display:flex;align-items:baseline;gap:8px}
.fdr .fd-nm b{font-weight:700;font-size:17.5px;line-height:1.3;color:var(--violet);overflow-wrap:anywhere;text-wrap:balance}
.fdr .fd-nm i{margin-left:auto;flex:none;font-style:normal;font-size:11.5px;font-weight:600;color:var(--muted)}
.fdr .fd-nm i.ok{color:var(--good)}.fdr .fd-nm i.no{color:var(--bad)}
.fdr .fd-tr .fd-al{font-size:13.5px;line-height:1.4;margin:1px 0 0;color:var(--muted)}
.fdr .fd-tr ul{margin:0;padding-left:1.05em}
.fdr .fd-tr li{font-size:15px;line-height:1.45;font-weight:500}
.fdr .fd-tr li .fd-th{font-size:13.5px}
.fdr .fd-tr .fd-also{font-size:13px;margin:0}
.fdr .fd-tr .fd-also .fd-th{font-size:12.5px}
.fdr .fd-props{display:flex;flex-wrap:wrap;gap:5px}
.fdr .fd-props span{font-size:12.5px;font-weight:600;line-height:1.3;border-radius:999px;padding:3px 9px;background:var(--surface-2);color:var(--ink)}
.fdr .fd-props .a{background:var(--good-soft);color:var(--good)}.fdr .fd-props .b{background:var(--violet-soft);color:var(--violet)}.fdr .fd-props .c{background:var(--safranin-soft);color:var(--safranin)}.fdr .fd-props .d{background:color-mix(in srgb,var(--g2) 16%,var(--surface));color:var(--g2)}
.fdr .fd-tr .fd-kv{font-size:13.5px;line-height:1.45;color:var(--muted)}.fdr .fd-tr .fd-kv b{color:var(--ink);font-weight:600}
@media (min-width:700px){.fdr .fd-tr{grid-template-columns:200px minmax(0,1fr)}.fdr .fd-tr>.r{grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:20px;align-items:center;padding:14px 20px}}
.fd-zoom{position:fixed;inset:0;z-index:9999;background:rgba(12,9,20,.86);display:flex;flex-wrap:wrap;align-content:center;align-items:center;justify-content:center;gap:12px;padding:20px;overflow:auto;cursor:zoom-out}
.fd-zoom .fd-pic{background:#fff;border-radius:12px;padding:10px;max-width:100%}
.fd-zoom .fd-pic img:not(.sp){display:block;max-width:100%;max-height:var(--ph,250px)}
.fd-zoom .x{position:fixed;top:14px;right:16px;color:#fff;font-size:15px;font-weight:600}
@media (prefers-reduced-motion:reduce){.fdr .fd-card .face,.fdr .fd-tile,.fdr .fd-meter i{transition:none}.fdr .fd-tile.wrong{animation:none}}`;
function fdSetup(){
  if(!document.getElementById("fdCss")){const s=document.createElement("style");s.id="fdCss";s.textContent=FD_CSS;document.head.appendChild(s);}
  if(!document.getElementById("fdFont")){const l=document.createElement("link");l.id="fdFont";l.rel="stylesheet";l.href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=IBM+Plex+Sans+Thai:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500&display=swap";document.head.appendChild(l);}}
/* picture only, sized to fit a box of max height mh */
function fdPic(k,mh,mw){const v=IMGS[k];if(!v)return "";if(mw&&typeof v!=="string")mh=Math.min(mh,mw*v.h/v.w);
  if(typeof v==="string")return `<span class="fd-pic" style="--ph:${mh}px"><img src="${v}" alt=""></span>`;
  return `<span class="fd-pic">${imgHTML(k,"").replace(`width:min(100%,${v.w}px)`,`width:${Math.round(Math.min(v.w,mh*v.w/v.h))}px;max-width:100%`)}</span>`;}
/* all pictures of a card (rich decks: 1–4, one per source file) or its text clue */
function fdPics(c,mh){if(!Array.isArray(c.k))return fdPic(c.k,mh);const L=c.k.filter(k=>IMGS[k]);if(!L.length)return `<div class="fd-clue">${esc(c.q||"")}</div>`;
  if(L.length===1)return fdPic(L[0],mh,300);
  const h=L.length===2?mh*.66:mh*.45;return `<div class="fd-pics">${L.map(k=>{const v=IMGS[k];return fdPic(k,h,L.length>3?122:typeof v!=="string"&&v.w/v.h>2.1?278:124);}).join("")}</div>`;}
const fdPic1=(c,mh)=>!Array.isArray(c.k)?fdPic(c.k,mh):c.k.some(k=>IMGS[k])?fdPic(c.k.find(k=>IMGS[k]),mh,150):`<span style="font-size:12.5px;line-height:1.35">${esc(c.q||"")}</span>`;
const fdEnTh=x=>{const m=/^(.*?)( \([^()]*[ก-๙][^()]*\))$/.exec(x);return m?esc(m[1])+`<span class="fd-th">${esc(m[2])}</span>`:esc(x);};
const fdSw=h=>(h||[]).map(x=>`<i class="fd-sw" style="background:${esc(x)}"></i>`).join("");   /* rows [label, value, [#hex]] = จุดสี (สีด้าย/สีซอง — user 28 Dec 2026 08:05) */
const fdBack=c=>`<div class="fd-bk"><div><div class="drug">${esc(c.n)}</div>${!c.rows&&(c.al||[]).length?`<div class="fd-al">= ${c.al.map(esc).join(" = ")}</div>`:""}</div>
  ${c.rows?`<div class="fd-rw">${c.rows.map(([a,b,h])=>`<span>${esc(a)}</span><b>${fdSw(h)}${esc(b)}</b>`).join("")}</div>`:""}
  <div><div class="fd-lb">Use (ใช้ทำอะไร)</div><ul>${(c.u||[]).map(x=>`<li>${fdEnTh(x)}</li>`).join("")}</ul>${(c.x||[]).length?`<div class="fd-also"><b>Also:</b> ${c.x.map(fdEnTh).join(" · ")}</div>`:""}</div>${c.t?`<div class="fd-tip">จุดสังเกต: ${esc(c.t)}</div>`:""}</div>`;
let FD=null;
/* topic picker: always shown first, even with only one deck (standing rule, every site) */
/* "จำได้" counts like Ward staff round: correct answers in a row, a wrong one starts over (user, 27 Dec 2026 19:54) — 3 in a row, every ward (ทวทว, user 27 Dec 2026 21:13).
   saved.st = {card index: correct in a row, 0 = latest wrong}; old saves (known list) come in as 1 in a row */
const fdNeed=()=>3;
function fdSt(o,n){const r={};if(o&&o.st&&typeof o.st==="object")Object.keys(o.st).forEach(i=>{if(+i<n&&Number.isFinite(o.st[i]))r[i]=o.st[i];});else if(o&&Array.isArray(o.known))o.known.forEach(i=>{if(i<n)r[i]=1;});return r;}
function fdKnown(D){try{const s=fdSt(JSON.parse(localStorage.getItem("fdrill-"+D.id+"-v1")||"{}"),D.cards.length);return Object.keys(s).filter(i=>s[i]>=fdNeed()).length;}catch(e){return 0;}}
function fdPick(decks){
  $("main").innerHTML=`<div class="fdr"><div class="fd-wrap">
    <a class="fd-back" href="#/${esc(ward)}/teach">← Teaching round</a>
    <div class="fd-head"><div class="fd-brand"><h1>Flashcard</h1><p>${esc(W_().cfg.name)} · เลือกเรื่องที่จะฝึก</p></div></div>
    ${fdView(decks).length?`<a class="fd-allcard" href="#/${esc(ward)}/tch/flash/all">${FD_TICON}<span><b>ดูรวมทั้งหมด</b><span class="d">ตารางรูปคู่คำตอบ ${fdView(decks).reduce((n,D)=>n+D.cards.length,0)} รายการ เลือกดูทีละกลุ่มหรือค้นหาชื่อได้</span></span><span class="go">→</span></a>`:""}
    <div class="fd-decks">${decks.map((D,i)=>{const k=fdKnown(D),n=D.cards.length;
      return `<a class="fd-deck" href="#/${esc(ward)}/tch/flash/${encodeURIComponent(D.id)}" style="--c:var(--g${i%6})">
        <span class="fd-tag">${String(i+1).padStart(2,"0")} · ${n} การ์ด</span>
        <b>${esc(D.title)}</b><span class="d">${esc(D.sub)}</span>
        <span class="fd-tally"><span>จำได้ <b>${k}</b>/<b>${n}</b></span><span class="fd-meter"><i style="width:${(k/n*100).toFixed(1)}%"></i></span></span></a>`;}).join("")}</div>
  </div></div>`;}
/* ดูรวมทั้งหมด (user, 27 Dec 2026 21:02): every deck of the ward as one two-sided table — picture on the left, name + uses on the right —
   with the same group chips / "เฉพาะที่ยังจำไม่ได้" filter as the card page. Read only: nothing here changes the correct-in-a-row counts */
const FD_TICON=`<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M9.5 4v16M3 9.3h18M3 14.7h18"/></svg>`;
const FD_IN={sxinst:"ssinst2"};   /* deck whose cards are all inside a bigger deck of the same ward → not listed twice */
const fdView=l=>l.filter(d=>!l.some(x=>x.id===FD_IN[d.id]));
const fdKs=c=>[].concat(c.k||[]).filter(k=>IMGS[k]);
function fdZoom(c){const L=fdKs(c);if(!L.length)return;const z=document.createElement("div");z.className="fd-zoom";z.setAttribute("role","dialog");z.setAttribute("aria-label",c.n);
  const mh=Math.max(130,(innerHeight-90)/L.length-34),mw=Math.min(innerWidth-64,680);z.innerHTML=`<span class="x">✕ ปิด</span>`+L.map(k=>fdPic(k,mh,mw)).join("");
  const off=()=>{z.remove();document.removeEventListener("keydown",esk);removeEventListener("hashchange",off);},esk=e=>{if(e.key==="Escape")off();};z.onclick=off;document.addEventListener("keydown",esk);addEventListener("hashchange",off);document.body.appendChild(z);}
function fdAll(decks){
  const KEY="fdrill-all-v1";let o={};try{o=JSON.parse(localStorage.getItem(KEY)||"{}")||{};}catch(e){}
  const V={deck:decks.some(d=>d.id===o.deck)?o.deck:"",off:new Set(Array.isArray(o.off)?o.off:[]),unk:!!o.unk,q:""},NEED=fdNeed();
  const save=()=>{try{localStorage.setItem(KEY,JSON.stringify({deck:V.deck,off:[...V.off],unk:V.unk}));}catch(e){}};
  const stOf={};decks.forEach(D=>{let x={};try{x=JSON.parse(localStorage.getItem("fdrill-"+D.id+"-v1")||"{}");}catch(e){}stOf[D.id]=fdSt(x,D.cards.length);});
  if(FD&&FD.S&&FD.S.match&&FD.S.match.timer)clearInterval(FD.S.match.timer);FD=null;
  const total=decks.reduce((n,D)=>n+D.cards.length,0),short=D=>D.h1[0],shown=()=>decks.filter(D=>!V.deck||D.id===V.deck);
  $("main").innerHTML=`<div class="fdr"><div class="fd-wrap">
    <a class="fd-back" href="#/${esc(ward)}/tch/flash">← Flashcard</a>
    <div class="fd-head"><div class="fd-brand"><h1>ดูรวมทั้งหมด</h1><p>ซ้ายเป็นรูป ขวาเป็น${decks.some(D=>D.qz)?"ชื่อและการใช้":"ชื่อ"} · แตะรูปเพื่อขยาย</p></div><div class="fd-tally"><span>แสดง <b id="faN">0</b>/<b>${total}</b></span></div></div>
    ${decks.length>1?`<div class="fd-tabs" role="tablist" id="faTabs">${[["","ทั้งหมด"],...decks.map(D=>[D.id,short(D)])].map(([v,t])=>`<button type="button" role="tab" data-v="${esc(v)}">${esc(t)}</button>`).join("")}</div>`:""}
    <label class="fd-find"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg><input id="faQ" type="search" placeholder="${decks.some(D=>D.qz)?"ค้นหาชื่อหรือการใช้":"ค้นหาชื่อ"}" autocomplete="off" aria-label="${decks.some(D=>D.qz)?"ค้นหาชื่อหรือการใช้":"ค้นหาชื่อ"}"></label>
    <div class="fd-filters" id="faF"></div>
    <div class="fd-opts"><label><input type="checkbox" id="faU"> เฉพาะที่ยังจำไม่ได้</label><button class="fd-link" id="faOn" type="button">เลือกทุกกลุ่ม</button><button class="fd-link" id="faOff" type="button">ไม่เลือกเลย</button></div>
    <div class="fd-stage" id="faL"></div></div></div>`;
  const keys=()=>shown().flatMap(D=>D.groups.map((g,i)=>D.id+":"+i));
  const hay=(D,c)=>[c.n,...(c.al||[]),...(c.rows||[]).map(x=>x[1]),...(c.u||[]),...(c.x||[])].join(" ").toLowerCase();
  const badge=v=>v===undefined?"":v>=NEED?`<i class="ok">✓ จำได้</i>`:v?`<i>ถูก ${v}/${NEED}</i>`:`<i class="no">ล่าสุดผิด</i>`;
  const tone=x=>/^synthetic|^natural/.test(x)?"b":/filament/.test(x)?"c":/^non-/.test(x)?"d":"a";
  const row=(D,c,i)=>{const L=fdKs(c),mw=innerWidth>=740?168:94,mh=(innerWidth>=740?[0,130,96,80]:[0,120,92,74])[L.length]||74,R=c.rows||[],gen=c.ch&&R.find(x=>x[0]==="Generic");
    return `<div class="fd-tr">${L.length?`<button class="l" type="button" data-z="${esc(D.id)}:${i}" aria-label="ขยายรูป ${esc(c.n)}">${L.map(k=>fdPic(k,mh,mw).replace("<img ",'<img loading="lazy" ')).join("")}</button>`:`<div class="l"><span class="q">${c.q&&c.q!==c.n?esc(c.q):"ไม่มีรูปในไฟล์"}</span></div>`}
      <div class="r"><div><div class="fd-nm"><b>${esc(c.n)}</b>${badge(stOf[D.id][i])}</div>${(c.al||[]).length?`<div class="fd-al">= ${c.al.map(esc).join(" = ")}</div>`:""}
        ${gen?`<div class="fd-kv">Generic: <b>${esc(gen[1])}</b></div><div class="fd-props" style="margin-top:6px">${c.ch.split(" · ").map(x=>`<span class="${tone(x)}">${esc(x)}</span>`).join("")}</div>${R.filter(x=>x[2]).map(x=>`<div class="fd-kv" style="margin-top:4px">${esc(x[0])}: ${fdSw(x[2])}<b>${esc(x[1])}</b></div>`).join("")}`:R.map(x=>`<div class="fd-kv">${esc(x[0])}: <b>${esc(x[1])}</b></div>`).join("")}</div>
      ${(c.u||[]).length?`<div><ul>${(c.u||[]).map(x=>`<li>${fdEnTh(x)}</li>`).join("")}</ul>${(c.x||[]).length?`<div class="fd-also" style="margin-top:5px"><b>Also:</b> ${c.x.map(fdEnTh).join(" · ")}</div>`:""}${c.t?`<div class="fd-tip" style="font-size:13px;margin-top:5px">จุดสังเกต: ${esc(c.t)}</div>`:""}</div>`:""}</div></div>`;};
  function chips(){document.querySelectorAll("#faTabs [data-v]").forEach(b=>b.setAttribute("aria-selected",b.dataset.v===V.deck));
    $("faF").innerHTML=shown().map(D=>D.groups.map((g,i)=>{const id=D.id+":"+i,n=D.cards.filter(c=>c.g===i).length;return `<button type="button" class="fd-chip" data-g="${esc(id)}" style="--c:var(--g${i%6})" aria-pressed="${!V.off.has(id)}"><span class="dot"></span>${!V.deck&&D.id==="sssuture"?"Suture · ":""}${esc(g.short)} <span class="n">${n}</span></button>`;}).join("")).join("");
    document.querySelectorAll("#faF .fd-chip").forEach(b=>b.onclick=()=>{const id=b.dataset.g;V.off.has(id)?V.off.delete(id):V.off.add(id);b.setAttribute("aria-pressed",!V.off.has(id));save();list();});}
  function list(){let n=0;const w=V.q.trim().toLowerCase().split(/\s+/).filter(Boolean);
    const h=shown().map(D=>D.groups.map((g,gi)=>{if(V.off.has(D.id+":"+gi))return "";
      const L=D.cards.map((c,i)=>[c,i]).filter(([c,i])=>c.g===gi&&!(V.unk&&(stOf[D.id][i]||0)>=NEED)&&w.every(x=>hay(D,c).includes(x)));if(!L.length)return "";n+=L.length;
      return `<section class="fd-sec" style="--c:var(--g${gi%6})"><header><b>${D.id==="sssuture"?"Suture · ":""}${esc(g.name)}</b><span>${L.length} รายการ</span></header>${L.map(([c,i])=>row(D,c,i)).join("")}</section>`;}).join("")).join("");
    $("faN").textContent=n;$("faL").innerHTML=h||`<div class="fd-summary fd-empty">ไม่มีรายการที่ตรงกับตัวกรอง — เลือกกลุ่มเพิ่ม ลบคำค้น หรือเอาติ๊ก "เฉพาะที่ยังจำไม่ได้" ออก</div>`;
    document.querySelectorAll("#faL [data-z]").forEach(b=>b.onclick=()=>{const [d,i]=b.dataset.z.split(":");fdZoom(decks.find(D=>D.id===d).cards[+i]);});}
  document.querySelectorAll("#faTabs [data-v]").forEach(b=>b.onclick=()=>{V.deck=b.dataset.v;save();chips();list();});
  $("faU").checked=V.unk;$("faU").onchange=e=>{V.unk=e.target.checked;save();list();};
  $("faQ").oninput=e=>{V.q=e.target.value;list();};
  $("faOn").onclick=()=>{keys().forEach(k=>V.off.delete(k));save();chips();list();};$("faOff").onclick=()=>{keys().forEach(k=>V.off.add(k));save();chips();list();};
  chips();list();}
function rFlash(){
  const decks=flashDecks();if(!decks.length){toast("ยังไม่มี flashcard ในวอร์ดนี้");go(ward+"/teach");return;}
  fdSetup();
  const a=tSeg();if(!a[1])return fdPick(decks);
  if(a[1]==="all"&&fdView(decks).length)return fdAll(fdView(decks));
  const D=decks.find(d=>d.id===a[1]);if(!D){go(ward+"/tch/flash");return;}
  const C=D.cards,KEY="fdrill-"+D.id+"-v1",store={load(){try{return JSON.parse(localStorage.getItem(KEY)||"{}");}catch(e){return {};}},save(o){try{localStorage.setItem(KEY,JSON.stringify(o));}catch(e){}}};
  const saved=store.load(),allG=D.groups.map((g,i)=>i);
  const S={mode:FD&&FD.deck===D.id?FD.mode:"flash",groups:new Set(Array.isArray(saved.groups)?saved.groups:allG),st:fdSt(saved,C.length),run:new Set(Array.isArray(saved.run)?saved.run.filter(i=>i<C.length):[]),fin:!!saved.fin,cnt:{ok:0,no:0},
    shuffle:saved.shuffle!==false,onlyUnknown:!!saved.onlyUnknown,best:saved.best||null,flash:null,quiz:null,match:null};
  if(FD&&FD.S&&FD.S.match&&FD.S.match.timer)clearInterval(FD.S.match.timer);
  FD={deck:D.id,S};
  const persist=()=>store.save({groups:[...S.groups],st:S.st,run:[...S.run],fin:S.fin,shuffle:S.shuffle,onlyUnknown:S.onlyUnknown,best:S.best});
  const NEED=fdNeed(),K=i=>(S.st[i]||0)>=NEED,nK=()=>C.reduce((n,c,i)=>n+(K(i)?1:0),0),mark=(i,ok)=>{S.st[i]=ok?(S.st[i]||0)+1:0;S.cnt[ok?"ok":"no"]++;if(S.onlyUnknown){if(S.fin){S.run.clear();S.fin=false;}S.run.add(i);}};
  /* no rounds (ทวทว, user 27 Dec 2026 21:13): cards keep coming for ever — reshuffled when the pool runs out, a wrong one comes back a few cards later.
     Only "เฉพาะที่ยังจำไม่ได้" ends: when every card of the chosen groups is 3 in a row. S.run = cards answered since the box was ticked (or since the last end) → what "Reset" puts back to wrong */
  const q=s=>document.querySelector(".fdr "+s);
  const sh=a=>{const b=a.slice();for(let i=b.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[b[i],b[j]]=[b[j],b[i]];}return b;};
  const gcol=g=>`var(--g${g%6})`,RICH=!!D.qz,mt=c=>c.md||c.n;
  const pool=()=>{let ids=C.map((c,i)=>i).filter(i=>S.groups.has(C[i].g));if(S.onlyUnknown)ids=ids.filter(i=>!K(i));return S.shuffle?sh(ids):ids;};
  $("main").innerHTML=`<div class="fdr"><div class="fd-wrap">
    <a class="fd-back" href="#/${esc(ward)}/tch/flash">← Flashcard</a>
    <div class="fd-head"><div class="fd-brand"><h1>${esc(D.h1[0])} <span class="arrow">→</span> ${esc(D.h1[1])}</h1><p>${esc(D.sub)}</p></div>
      <div class="fd-tally"><span>จำได้ <b id="fdKnown">0</b>/<b id="fdTotal">0</b></span><span class="fd-meter"><i id="fdMeter"></i></span></div></div>
    <div class="fd-tabs four" role="tablist"><button type="button" role="tab" data-fmode="flash">Flashcards</button><button type="button" role="tab" data-fmode="quiz">Quiz 4 ตัวเลือก</button><button type="button" role="tab" data-fmode="match">Match</button><button type="button" id="fdToAll">ดูทั้งหมด</button></div>
    <div class="fd-filters" id="fdFilters"></div>
    <div class="fd-opts"><label><input type="checkbox" id="fdShuffle"> สลับลำดับ</label><label><input type="checkbox" id="fdUnknown"> เฉพาะที่ยังจำไม่ได้</label><span id="fdReset"></span></div>${NEED>1?`<div class="fd-stk" id="fdStk"></div>`:""}
    <div class="fd-stage" id="fdStage"></div>
    <div class="fd-foot">Flashcards: แตะการ์ดหรือกด Space เพื่อพลิก · ← / 1 = ยังจำไม่ได้ · → / 2 = จำได้แล้ว &nbsp;·&nbsp; Quiz: กด 1–4 เลือก, Enter ไปข้อถัดไป · ${NEED>1?`ต้องถูกติดกัน ${NEED} ครั้งถึงนับว่าจำได้ (นับรวม Flashcards และ Quiz) ผิดเมื่อไหร่นับใหม่ · ทำได้เรื่อย ๆ ไม่มีจบรอบ ถ้าติ๊ก "เฉพาะที่ยังจำไม่ได้" จะจบเมื่อถูกครบทุกใบ · `:""}ความคืบหน้าเก็บไว้ในเบราว์เซอร์เครื่องนี้เท่านั้น</div>
  </div></div>`;
  const stage=()=>$("fdStage");
  function renderTally(){const kn=nK();$("fdKnown").textContent=kn;$("fdTotal").textContent=C.length;$("fdMeter").style.width=(kn/C.length*100)+"%";
    document.querySelectorAll(".fdr .fd-chip").forEach(ch=>{const g=+ch.dataset.g,all=C.filter(c=>c.g===g).length,k=C.reduce((n,c,i)=>n+(c.g===g&&K(i)?1:0),0);ch.querySelector(".n").textContent=`${k}/${all}`;});
    const sk=$("fdStk");if(sk){const n=[0,0,0,0];C.forEach((c,i)=>{if(!S.groups.has(c.g)||K(i))return;const v=S.st[i];n[v===undefined?3:v]++;});sk.innerHTML=`ยังจำไม่ได้: ล่าสุดผิด <b>${n[0]}</b> · ถูก 1 ครั้ง <b>${n[1]}</b> · ถูก 2 ครั้ง <b>${n[2]}</b> · ยังไม่เคยทำ <b>${n[3]}</b>`;}}
  function renderFilters(){const f=$("fdFilters");
    f.innerHTML=D.groups.map((g,i)=>`<button type="button" class="fd-chip" data-g="${i}" style="--c:${gcol(i)}" aria-pressed="${S.groups.has(i)}" title="${esc(g.name)}"><span class="dot"></span>${esc(g.short)} <span class="n"></span></button>`).join("");
    f.querySelectorAll(".fd-chip").forEach(ch=>ch.onclick=()=>{const g=+ch.dataset.g;if(S.groups.has(g)){if(S.groups.size>1)S.groups.delete(g);}else S.groups.add(g);ch.setAttribute("aria-pressed",S.groups.has(g));persist();restart();});}
  const take=Q=>{if(S.onlyUnknown)Q.q=Q.q.filter(i=>!K(i));if(!Q.q.length){Q.q=pool();if(Q.q.length>1&&Q.q[0]===Q.cur)Q.q.push(Q.q.shift());}Q.cur=Q.q.length?Q.q.shift():null;};
  const back=(Q,i)=>{Q.q=Q.q.filter(x=>x!==i);if(Q.q.length<6)Q.q.push(...pool().filter(x=>x!==i&&!Q.q.includes(x)));Q.q.splice(Math.min(Q.q.length,4+Math.floor(Math.random()*3)),0,i);};
  const prog=u=>{const left=C.reduce((n,c,i)=>n+(S.groups.has(c.g)&&!K(i)?1:0),0);
    return `<div class="fd-progress"><span>${S.onlyUnknown?`เหลือ ${left} ใบที่ยังไม่ครบ ${NEED} ครั้งติด`:`${u} ${S.cnt.ok+S.cnt.no+1}`}</span><span>ถูก ${S.cnt.ok} · ผิด ${S.cnt.no}</span></div>`;};
  function renderDone(st){S.fin=true;persist();const R=[...S.run].filter(i=>S.groups.has(C[i].g)),more=D.groups.map((g,i)=>[g,i,C.reduce((n,c,j)=>n+(c.g===i&&!K(j)?1:0),0)]).filter(x=>!S.groups.has(x[1])&&x[2]);
    st.innerHTML=`<div class="fd-summary"><h2>จบรอบแล้ว</h2><div>ทุกใบในหมวดที่เลือกถูก ${NEED} ครั้งติดแล้ว${R.length?` · รอบนี้ทำไป <b>${R.length}</b> ใบ`:""}</div>
      ${R.length?`<div class="fd-opt"><button class="fd-btn again" id="fdRun0" type="button">Reset ${R.length} ใบที่ทำในรอบนี้</button><span>นับเป็นตอบผิด แล้วเริ่มใหม่ ใบอื่นไม่เปลี่ยน</span></div>`:""}
      <div class="fd-opt"><button class="fd-btn primary" id="fdGoOn" type="button">ทำต่อเรื่อย ๆ</button><span>เอาติ๊ก "เฉพาะที่ยังจำไม่ได้" ออก แล้วทำหมวดเดิมต่อ</span></div>
      ${more.length?`<div class="fd-opt"><span>หรือเลือกหมวดเพิ่ม แล้วทำต่อ</span><div class="fd-filters">${more.map(([g,i,n])=>`<button type="button" class="fd-chip" data-more="${i}" style="--c:${gcol(i)}"><span class="dot"></span>${esc(g.short)} <span class="n">+${n}</span></button>`).join("")}</div></div>`:""}</div>`;
    {const x=st.querySelector(".fd-summary"),t=x.getBoundingClientRect().top;if(t<90)scrollBy(0,t-110);}
    if(R.length)$("fdRun0").onclick=()=>{R.forEach(i=>{S.st[i]=0;});S.run.clear();S.fin=false;S.cnt={ok:0,no:0};persist();restart();};
    $("fdGoOn").onclick=()=>{S.onlyUnknown=false;S.run.clear();S.fin=false;S.cnt={ok:0,no:0};$("fdUnknown").checked=false;persist();restart();};
    st.querySelectorAll("[data-more]").forEach(b=>b.onclick=()=>{S.groups.add(+b.dataset.more);persist();renderFilters();restart();});}
  /* ---- Flashcards ---- */
  function startFlash(){S.flash={q:[],cur:null,flipped:false};take(S.flash);}
  function renderFlash(){const F=S.flash,st=stage();if(!st)return;
    if(F.cur===null)return renderDone(st);
    const i=F.cur,c=C[i];
    st.innerHTML=`${prog("ใบที่")}
      <div class="fd-card ${RICH?"rich":""}${D.cards.some(x=>x.ch)?" sut":""} ${F.flipped?"flipped":""}" id="fdCard" role="button" tabindex="0" aria-label="พลิกการ์ด">
        <div class="face front" style="--c:${gcol(c.g)}"><span class="fd-tag">${esc(D.groups[c.g].short)}</span><span class="side">${esc(D.front)}</span>
          ${fdPics(c,RICH?270:250)}<div class="fd-ask">${esc(D.ask)}</div>
          ${K(i)?`<span class="known-badge">✓ ${NEED>1?`จำได้แล้ว · ถูกติดกัน ${S.st[i]} ครั้ง`:"เคยจำได้"}</span>`:NEED>1&&S.st[i]!==undefined?`<span class="stk-badge">${S.st[i]?`ถูกติดกัน ${S.st[i]}/${NEED}`:"ล่าสุดผิด"}</span>`:""}<span class="fd-hint">แตะเพื่อพลิก</span></div>
        <div class="face back" style="--c:${gcol(c.g)}"><span class="fd-tag">${esc(D.groups[c.g].short)}</span><span class="side">${esc(D.back)}</span>
          ${RICH?fdBack(c):`<div class="drug">${esc(c.n)}</div>`}</div></div>
      <div class="fd-row"><button class="fd-btn again" id="fdAgain" type="button" ${F.flipped?"":"disabled"}><kbd>←</kbd> ยังจำไม่ได้</button>
        <button class="fd-btn know" id="fdKnow" type="button" ${F.flipped?"":"disabled"}>จำได้แล้ว <kbd>→</kbd></button></div>
      ${F.flipped?"":`<button class="fd-btn primary" id="fdFlip" type="button">ดูคำตอบ <kbd>Space</kbd></button>`}`;
    const flip=()=>{F.flipped=!F.flipped;renderFlash();};
    $("fdCard").onclick=flip;$("fdCard").onkeydown=e=>{if(e.key==="Enter"){e.preventDefault();flip();}};
    if($("fdFlip"))$("fdFlip").onclick=flip;$("fdAgain").onclick=()=>flashAnswer(false);$("fdKnow").onclick=()=>flashAnswer(true);}
  function flashAnswer(ok){const F=S.flash;if(!F.flipped||F.cur===null)return;const i=F.cur;mark(i,ok);if(!ok)back(F,i);take(F);
    F.flipped=false;persist();renderTally();renderFlash();}
  /* ---- Quiz ---- */
  function startQuiz(){S.quiz={q:[],cur:null,answered:null,opts:null};take(S.quiz);}
  const qv=(c,f)=>f==="u"?(c.u||[]).join(" · "):f==="c"?c.ch||"":f==="m"?mt(c):c.n,qk=c=>{const L=(D.qz||[]).filter(z=>qv(c,z.f)&&!(z.f==="m"&&c.n===mt(c)));return L.length?L[Math.floor(Math.random()*L.length)]:{f:"n",ask:"ข้อนี้คืออะไร?"};};
  function buildOpts(i,f){const c=C[i],right=RICH?qv(c,f):c.n;
    if(RICH){const ok=x=>x!==c&&qv(x,f)&&qv(x,f)!==right&&!(c.am&&x.am===c.am)&&!(f==="u"&&c.fam&&x.fam===c.fam),V=L=>sh(L).map(x=>qv(x,f)),P=[];
      for(const d of [...V(C.filter(x=>ok(x)&&x.g===c.g)),...V(C.filter(ok))]){if(!P.includes(d))P.push(d);if(P.length===3)break;}return sh([right,...P]);}
    const same=sh(C.filter((x,j)=>j!==i&&x.g===c.g&&x.n!==right).map(x=>x.n)),other=sh(C.filter((x,j)=>j!==i&&x.n!==right).map(x=>x.n)),picks=[];
    for(const d of [...same,...other]){if(!picks.includes(d))picks.push(d);if(picks.length===3)break;}return sh([right,...picks]);}
  function renderQuiz(){const Q=S.quiz,st=stage();if(!st)return;
    if(Q.cur===null)return renderDone(st);
    const i=Q.cur,c=C[i];if(!Q.opts){Q.kind=RICH?qk(c):null;Q.opts=buildOpts(i,Q.kind&&Q.kind.f);}const a=Q.answered,R=Q.right=RICH?qv(c,Q.kind.f):c.n;
    st.innerHTML=`${a===null?prog("ข้อที่"):Q.head}
      <div class="fd-qcard" style="--c:${gcol(c.g)}"><span class="fd-tag">${esc(D.groups[c.g].short)}</span>
        ${RICH?fdPics(c,230):fdPic(c.k,230)}<div class="fd-ask" style="margin-top:-6px;text-align:center">${esc(Q.kind?Q.kind.ask:D.qask)}</div>
        <div class="fd-choices">${Q.opts.map((d,k)=>{let cls="";if(a!==null){if(d===R)cls="ok";else if(k===a)cls="no";}
          return `<button class="fd-choice ${cls}" type="button" data-k="${k}" ${a!==null?"disabled":""}><span class="k">${k+1}</span><span class="t">${esc(d)}</span></button>`;}).join("")}</div>
        <div class="fd-feedback ${a===null?"":(Q.opts[a]===R?"ok":"no")}">${a===null?"":(Q.opts[a]===R?"ถูกต้อง":"ยังไม่ใช่ — คำตอบคือ "+esc(R))}</div>
        ${a!==null&&RICH?`<div class="fd-ans">${fdBack(c)}</div>`:""}
        ${a!==null?`<button class="fd-btn primary" id="fdQNext" type="button">ข้อถัดไป <kbd>Enter</kbd></button>`:""}</div>`;
    st.querySelectorAll(".fd-choice").forEach(b=>b.onclick=()=>quizPick(+b.dataset.k));
    if($("fdQNext")){$("fdQNext").onclick=quizNext;$("fdQNext").focus({preventScroll:true});}}
  function quizPick(k){const Q=S.quiz;if(Q.answered!==null||Q.cur===null||k>=Q.opts.length)return;const i=Q.cur;Q.head=prog("ข้อที่");Q.answered=k;
    if(Q.opts[k]===Q.right){mark(i,true);}else{mark(i,false);back(Q,i);}persist();renderTally();renderQuiz();}
  function quizNext(){const Q=S.quiz;if(Q.answered===null)return;take(Q);Q.answered=null;Q.opts=null;renderQuiz();}
  /* ---- Match ---- */
  function startMatch(){const ids=pool(),picked=[],used=new Set();
    for(const i of (S.shuffle?ids:sh(ids))){if(!used.has(mt(C[i]))){picked.push(i);used.add(mt(C[i]));}if(picked.length===6)break;}
    S.match={tiles:sh([...picked.map(i=>({i,t:"b"})),...picked.map(i=>({i,t:"d"}))]),sel:null,done:new Set(),start:null,end:null,errors:0,timer:null};}
  const fmt=ms=>(ms/1000).toFixed(1)+" s";
  function renderMatch(){const M=S.match,st=stage();if(!st)return;
    if(M.tiles.length<4){st.innerHTML=`<div class="fd-summary fd-empty">ต้องมีอย่างน้อย 2 คู่ — เลือกกลุ่มเพิ่ม</div>`;return;}
    const pairs=M.tiles.length/2;
    if(M.done.size===pairs){const t=M.end-M.start,isBest=!S.best||t<S.best;if(isBest&&pairs===6){S.best=t;persist();}
      st.innerHTML=`<div class="fd-summary"><h2>${fmt(t)}</h2>
        <div class="fd-stats"><span><b>${pairs}</b>คู่</span><span><b>${M.errors}</b>จับคู่ผิด</span><span><b>${S.best?fmt(S.best):"–"}</b>สถิติดีสุด</span></div>
        <div class="fd-row"><button class="fd-btn primary" id="fdMNew" type="button">เล่นอีกรอบ</button></div></div>`;
      $("fdMNew").onclick=()=>{startMatch();renderMatch();};return;}
    st.innerHTML=`<div class="fd-progress"><span>${esc(D.mlabel)} · ${M.done.size}/${pairs}</span><span id="fdMt">${M.start?fmt(Date.now()-M.start):"แตะเพื่อเริ่มจับเวลา"}</span></div>
      <div class="fd-mgrid">${M.tiles.map((x,k)=>{const c=C[x.i];
        return `<button type="button" class="fd-tile ${x.t==="b"?"bugt":"drugt"} ${M.done.has(x.i)?"done":""} ${M.sel===k?"sel":""}" data-k="${k}" style="${x.t==="b"?`border-left:4px solid ${gcol(c.g)}`:""}">${x.t==="b"?(RICH?fdPic1(c,96):fdPic(c.k,96)):esc(mt(c))}</button>`;}).join("")}</div>
      <div class="fd-row"><button class="fd-btn" id="fdMShuf" type="button">สุ่มชุดใหม่</button></div>`;
    st.querySelectorAll(".fd-tile").forEach(t=>t.onclick=()=>matchPick(+t.dataset.k));
    $("fdMShuf").onclick=()=>{clearInterval(M.timer);startMatch();renderMatch();};}
  function matchPick(k){const M=S.match;
    if(!M.start){M.start=Date.now();M.timer=setInterval(()=>{const e=$("fdMt");if(!e){clearInterval(M.timer);return;}if(S.mode==="match"&&M.start&&!M.end)e.textContent=fmt(Date.now()-M.start);},100);}
    if(M.sel===null){M.sel=k;renderMatch();return;}if(M.sel===k){M.sel=null;renderMatch();return;}
    const a=M.tiles[M.sel],b=M.tiles[k];
    if(a.i===b.i&&a.t!==b.t){M.done.add(a.i);M.sel=null;if(M.done.size===M.tiles.length/2){M.end=Date.now();clearInterval(M.timer);}renderMatch();}
    else{M.errors++;const prev=M.sel;M.sel=null;renderMatch();
      [prev,k].forEach(x=>{const t=document.querySelector(`.fdr .fd-tile[data-k="${x}"]`);if(t){t.classList.add("wrong");setTimeout(()=>t.classList.remove("wrong"),380);}});}}
  /* ---- shell ---- */
  function restart(){if(S.match&&S.match.timer)clearInterval(S.match.timer);
    if(S.mode==="flash"){startFlash();renderFlash();}else if(S.mode==="quiz"){startQuiz();renderQuiz();}else{startMatch();renderMatch();}renderTally();}
  function setMode(m){S.mode=m;FD.mode=m;document.querySelectorAll(".fdr [data-fmode]").forEach(b=>b.setAttribute("aria-selected",b.dataset.fmode===m));restart();}
  document.querySelectorAll(".fdr [data-fmode]").forEach(b=>b.onclick=()=>setMode(b.dataset.fmode));
  $("fdToAll").onclick=()=>{let o={};try{o=JSON.parse(localStorage.getItem("fdrill-all-v1")||"{}")||{};}catch(e){}o.deck=decks.some(x=>x.id===FD_IN[D.id])?FD_IN[D.id]:D.id;try{localStorage.setItem("fdrill-all-v1",JSON.stringify(o));}catch(e){}go(ward+"/tch/flash/all");};
  $("fdShuffle").checked=S.shuffle;$("fdUnknown").checked=S.onlyUnknown;
  $("fdShuffle").onchange=e=>{S.shuffle=e.target.checked;persist();restart();};
  $("fdUnknown").onchange=e=>{S.onlyUnknown=e.target.checked;S.run.clear();S.fin=false;S.cnt={ok:0,no:0};persist();restart();};
  function resetUI(){const w=$("fdReset");w.innerHTML=`<button class="fd-link" id="fdResetBtn" type="button">ล้างความคืบหน้า</button>`;
    $("fdResetBtn").onclick=()=>{w.innerHTML=`<span class="fd-confirm">ล้างการ์ดที่จำได้ทั้งหมด? <button class="danger" id="fdRYes" type="button">ล้าง</button><button id="fdRNo" type="button">ยกเลิก</button></span>`;
      $("fdRYes").onclick=()=>{S.st={};S.run.clear();S.fin=false;S.cnt={ok:0,no:0};S.best=null;persist();resetUI();restart();};$("fdRNo").onclick=resetUI;};}
  resetUI();
  FD.key=e=>{if(!document.querySelector(".fdr")||e.target.matches("input,textarea,[contenteditable='true']"))return;
    if(S.mode==="flash"&&S.flash&&S.flash.cur!==null){
      if(e.key===" "){e.preventDefault();S.flash.flipped=!S.flash.flipped;renderFlash();}
      else if(e.key==="ArrowRight"||e.key==="2")flashAnswer(true);else if(e.key==="ArrowLeft"||e.key==="1")flashAnswer(false);}
    else if(S.mode==="quiz"&&S.quiz){if(["1","2","3","4"].includes(e.key))quizPick(+e.key-1);else if(e.key==="Enter"&&S.quiz.answered!==null){e.preventDefault();quizNext();}}};
  renderFilters();setMode(S.mode);}
document.addEventListener("keydown",e=>{if(FD&&FD.key)FD.key(e);});
