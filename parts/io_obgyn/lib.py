import json,re
D="2027-01-01"
def box(h,ref,body): return f'<div class="box"><h3>{h} <span class="ref">{ref}</span></h3>{body}</div>'
def ul(*a): return '<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def ol(*a): return '<ol>'+''.join(f'<li>{x}</li>' for x in a)+'</ol>'
def tb(hd,*rows): return '<table><tr>'+''.join(f'<th>{x}</th>' for x in hd)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
def gl(src,body): return f'<div class="glsec"><div class="glh">📘 Guideline <span class="glsrc">{src}</span></div>{body}</div>'
def df(x): return f'<p><span class="warn">! ต่าง</span> {x}</p>'
def ex(x): return f'<p><span class="chip g">📖 อธิบาย</span> {x}</p>'
def fig(n,c): return f'<div class="fig">{{{{IMG:{n}}}}}<div class="cap">{c}</div></div>'
def intro(x): return f'<div class="iointro">{x}</div>'
def fin(items,mn): return box('🎯 ตอบสอบ','',ul(*items)+f'<div class="mn">{mn}</div>')
def page(id,title,topics,html,refs): return dict(id=id,title=title,topics=topics,rev=1,upd=D,html=html,refs=[{"t":r} if isinstance(r,str) else {"t":r[0],"u":r[1]} for r in refs])
def save(fn,pages): json.dump(pages,open(fn,'w'),ensure_ascii=False,indent=1); print(fn,[(p['id'],len(p['html'])) for p in pages])
