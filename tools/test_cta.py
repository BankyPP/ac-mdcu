# python3 tools/test_cta.py <ctaId> <จำนวนข้อ> → ทดสอบแท็บ Quiz ของ CTA บนเว็บในเครื่อง (เปิด server ก่อน: cd docs && python3 -m http.server 8765 · ใช้ /home/claude/cta.json)
import asyncio,sys,json
from playwright.async_api import async_playwright
CID,N=sys.argv[1],int(sys.argv[2])
procs=[dict(p,rows=p['rows']) for p in json.load(open('/home/claude/cta.json')) if p['id']==CID]
U='http://127.0.0.1:8765/index.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':390,'height':844});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    await pg.goto(U);await pg.wait_for_timeout(800)
    await pg.evaluate("""(pr)=>localStorage.setItem('ac-sx-mcq-mdcu-y4-v1-site-v3-bank',JSON.stringify({'tch|all|cta':{rows:[],procs:pr,gone:[],ts:Date.now(),c:Date.now()}}))""",procs)
    await pg.goto(U+'#/'+procs[0]['ward']+'/tch/cta/'+CID);await pg.reload();await pg.wait_for_timeout(5000)
    await pg.get_by_text('Quiz',exact=False).first.click();await pg.wait_for_timeout(6000)
    print((await pg.inner_text('#tBody'))[:700]);await pg.screenshot(path='/tmp/cta1.png')
    await pg.click('#cqGo');await pg.wait_for_timeout(1500)
    print((await pg.inner_text('#main'))[:500]);await pg.screenshot(path='/tmp/cta_q.png')
    await pg.click('.opt >> nth=0');await pg.click('#confirm');await pg.wait_for_timeout(900)
    t=await pg.inner_text('#main');print(len(t));print(t[500:1800]);await pg.screenshot(path='/tmp/cta2.png',full_page=True)
    print('errors',errs);await b.close()
asyncio.run(main())
