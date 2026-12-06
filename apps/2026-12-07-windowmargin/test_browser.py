from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert '要調整' in page.locator('#status').inner_text()
    assert page.locator('#gap').inner_text()=='0 mm'
    assert page.locator('#leaks').inner_text()=='1 件'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text()); assert (report['best']['x'],report['best']['y'])==(4,0); print('sample',report['count'],report['best'])
    page.locator('#apply').click();assert '満たします' in page.locator('#status').inner_text();assert page.locator('#apply').is_disabled()
    page.locator('#address').fill('0,0,0,2');assert page.locator('#save').is_disabled();page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#reset').click();page.locator('#limit').fill('0');page.locator('#run').click();assert 'なし' in page.locator('#suggest').inner_text()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    # Independent oracle: enumerate every discrete translation of the insert, not swept rectangles.
    n=page.evaluate('''()=>{let seed=729;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};for(let i=0;i<500;i++){const rect=()=>({x:rnd(15),y:rnd(15),w:1+rnd(5),h:1+rnd(5)});const p={ew:20,eh:20,dx:rnd(4),dy:rnd(4),margin:rnd(3),limit:3,win:rect(),address:rect(),hidden:[rect(),rect()]};const oracle=(x,y)=>{let gap=Infinity,hidden=[false,false],fits=true;for(let u=-p.dx;u<=p.dx;u++)for(let v=-p.dy;v<=p.dy;v++){const a=p.address,w=p.win,X=x+u,Y=y+v;gap=Math.min(gap,a.x+X-w.x,a.y+Y-w.y,w.x+w.w-(a.x+X+a.w),w.y+w.h-(a.y+Y+a.h));for(const [j,h] of p.hidden.entries())if(!(h.x+X>w.x+w.w||h.x+X+h.w<w.x||h.y+Y>w.y+w.h||h.y+Y+h.h<w.y))hidden[j]=true;for(const h of [a,...p.hidden])if(h.x+X<0||h.y+Y<0||h.x+X+h.w>p.ew||h.y+Y+h.h>p.eh)fits=false}return {gap,hidden,fits,ok:gap>=p.margin&&!hidden.some(Boolean)&&fits}};let count=0,opts=[];for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++){const q=oracle(x,y),r=evaluate(p,x,y);for(const k of ['gap','hidden','fits','ok'])if(JSON.stringify(q[k])!==JSON.stringify(r[k]))throw Error('oracle mismatch '+i+' '+k);if(q.ok){count++;opts.push({x,y,d:x*x+y*y,gap:q.gap})}}opts.sort((a,b)=>a.d-b.d||b.gap-a.gap||a.x-b.x||a.y-b.y);const r=solve(p);if(r.count!==count||Boolean(r.best)!==Boolean(opts[0])||(r.best&&(r.best.x!==opts[0].x||r.best.y!==opts[0].y)))throw Error('solve mismatch '+i)}return 500}''')
    assert n==500 and not errors and not external,(errors,external)
    b.close()
print('PASS: 500 generated cases × 49 layout translations; set_content, downloads, apply, refusal, invalidation, mobile, no page errors or HTTP requests')
