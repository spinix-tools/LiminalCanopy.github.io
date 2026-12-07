from pathlib import Path
from playwright.sync_api import sync_playwright
import json, os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#before').inner_text()=='3,200' and page.locator('#after').inner_text()=='0'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    # Canvas uses the browser's own fill-rule implementation as an independent oracle.
    checks=page.evaluate('''()=>{let count=0;const ctx=document.createElement('canvas').getContext('2d');const inputs=[nested,overlap,'0,0 4,0 4,4 0,4 0,0 4,0 4,4 0,4','0,0 8,0 8,2 2,2 2,8 0,8\\n1,1 6,1 6,6 1,6'];for(const text of inputs){const r=analyze(parse(text));for(let m=0;m<r.states;m++){const p=new Path2D(pathData(r.polys,m));for(const c of r.cells){const x=c.x+c.dx/2,y=c.y+c.dy/2;if(ctx.isPointInPath(p,x,y,'nonzero')!==(sum(c.w,m)!==0)||ctx.isPointInPath(p,x,y,'evenodd')!==c.target)throw Error('Canvas mismatch');count+=2}}}return count}''')
    page.click('#overlap'); assert page.locator('#after').inner_text()=='400'
    with page.expect_download() as info: page.click('#svg')
    svg=Path(info.value.path()).read_text(); assert 'fill-rule="nonzero"' in svg and '<script' not in svg
    with page.expect_download() as info: page.click('#json')
    data=json.loads(Path(info.value.path()).read_text()); assert data['best']==400 and data['states']==8
    page.fill('#input','bad'); assert page.locator('#results').is_hidden(); page.click('#run'); assert page.locator('#error').inner_text()
    page.click('#nested'); page.locator('#proposal').click(position={'x':40,'y':40}); assert 'セル' in page.locator('#inspect').inner_text()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print(f'Chromium: {checks} native Canvas fill comparisons, sample switch, cell inspection, SVG/JSON downloads, stale invalidation, invalid input, 390px, no JS errors or HTTP requests passed')
