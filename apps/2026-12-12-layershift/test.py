"""Run with Python 3, playwright and /usr/bin/chromium (or installed Playwright Chromium)."""
from pathlib import Path
import random, json, shutil
from playwright.sync_api import sync_playwright

root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':920},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats b').all_text_contents()==['2','3','1']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    # Compare the model with actual Chromium CSS cascade using a unique color for each rule.
    rng=random.Random(43)
    selectors=['*','button','div','.a','.b','#x','#y','button.a','.a.b','#x.a','#x#x','div#y.b','.a.a']
    targets=['button#x.a.b','div#y.b','button.a','div.a.b','p.other']
    batch=[]
    for _ in range(200):
        layers=['l1','l2','l3']; order=layers[:]; rng.shuffle(order)
        rules=[]
        for j in range(rng.randint(1,20)):
            rules.append([f'R{j}',rng.choice(layers+['-']),rng.choice(selectors),f'#{j+1:06x}',rng.choice(['normal','important'])])
        batch.append({'order':order,'rules':rules,'targets':targets})
    result=page.evaluate('''batch=>{let checked=0;for(const s of batch){const frame=document.createElement('iframe');document.body.append(frame);const d=frame.contentDocument;const style=d.createElement('style');style.textContent='@layer '+s.order.join(',')+';'+s.rules.map(([id,l,sel,col,flag])=>{const rule=sel+'{color:'+col+(flag==='important'?' !important':'')+'}';return l==='-'?rule:'@layer '+l+'{'+rule+'}'}).join('');d.head.append(style);const model=parse(s.order.join(','),s.order.join(','),s.rules.map(r=>r.join('|')).join('\\n'),s.targets.map((t,i)=>i+'|'+t).join('\\n'));for(const r of compare(model)){const t=parseSelector(r.selector,true),e=d.createElement(t.tag);if(t.ids.length)e.id=t.ids[0];e.className=t.classes.join(' ');d.body.append(e);const actual=frame.contentWindow.getComputedStyle(e).color;const rgb=r.a[0]?.color;const expected=rgb?'rgb('+[1,3,5].map(i=>parseInt(rgb.slice(i,i+2),16)).join(', ')+')':'rgb(0, 0, 0)';if(actual!==expected)throw Error(JSON.stringify({s,r,actual,expected}));checked++}frame.remove()}return checked}''',batch)
    assert result==1000
    # Error cases / stale result, swap, download, reset.
    for field,value in [('a','base, components, inherit'),('b','base,base'),('b','base, other, utilities'),('rules','X|base|div > p|#ffffff|normal'),('rules','X|base|.a|red|normal'),('rules','X|base|.a|#ffffff|normal\nX|base|.b|#000000|normal'),('cases','X|*'),('cases','X|div#x#y')]:
        page.locator('#reset').click();page.locator('#'+field).fill(value);assert page.locator('#save').is_disabled();page.locator('#run').click();assert page.locator('#error').inner_text();assert page.locator('#output').is_hidden()
    page.locator('#reset').click();page.locator('#swaps button').first.click();assert page.locator('#stats b').all_text_contents()[0] in ['1','2']
    with page.expect_download() as dl:page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text());assert data['model']['B']==[x.strip() for x in page.locator('#b').input_value().split(',')]
    page.locator('#reset').click();assert page.locator('#stats b').all_text_contents()==['2','3','1']
    # Maximum supported counts.
    page.evaluate('''()=>{const m=parse('a,b,c,d,e,f','f,e,d,c,b,a',Array.from({length:60},(_,i)=>i+'|'+['a','b','c','d','e','f'][i%6]+'|.x|#123456|normal').join('\\n'),Array.from({length:30},(_,i)=>i+'|div.x').join('\\n'));if(compare(m).length!==30||swaps(m).length!==5)throw Error('limit')}''')
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('PASS: Chromium native cascade 1000/1000; 8 invalid inputs; sample, swap, download, reset, 60x30 boundary, 390px layout; 0 JS errors / HTTP requests')
    browser.close()
