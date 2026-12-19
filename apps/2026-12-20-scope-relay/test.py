from pathlib import Path
from playwright.sync_api import sync_playwright
import random, itertools
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#options article').count()==4
    assert '事例ページ、アニメーション' in page.locator('#options article').nth(1).inner_text()
    assert 'アクセシビリティ確認' not in page.locator('#options').inner_text()
    assert '延期候補：事例ページ、アニメーション' in page.locator('#draft').input_value()
    page.locator('#options article').first.get_by_role('button').click()
    assert '46,000' in page.locator('#draft').input_value()
    page.locator('#draft').fill('編集済み')
    with page.expect_download() as dl: page.locator('#download').click()
    assert Path(dl.value.path()).read_text()=='編集済み'
    page.locator('#hours').fill('0.1')
    assert page.locator('#download').is_disabled()
    page.locator('#run').click(); assert '刻み' in page.locator('#msg').inner_text()
    page.locator('#reset').click();page.locator('#tasks').fill('必須作業 | 100 | 100000 | 0 | 必須')
    page.locator('#run').click();assert page.locator('#options article').count()==1
    page.locator('#hours').fill('1');page.locator('#cost').fill('100');page.locator('#run').click()
    assert '延期不要' in page.locator('#options').inner_text()
    page.locator('#tasks').fill('a | 1 | 0 | 1 | 任意\na | 2 | 0 | 2 | 必須');page.locator('#run').click();assert '重複' in page.locator('#msg').inner_text()
    page.locator('#reset').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    rng=random.Random(42)
    for _ in range(250):
        tasks=[dict(name=str(i),h=rng.randrange(9),c=rng.randrange(9),loss=rng.randrange(5),optional=rng.choice([True,True,False])) for i in range(rng.randrange(9))]
        h,c,sh,sc=[rng.randrange(12) for i in range(4)]
        opts=[t for t in tasks if t['optional'] and (t['h'] or t['c'])]; cand=[]
        for n in range(len(opts)+1):
            for combo in itertools.combinations(range(len(opts)),n):
                H=sum(opts[i]['h'] for i in combo);C=sum(opts[i]['c'] for i in combo);L=sum(opts[i]['loss'] for i in combo)
                if H+sh>=h and C+sc>=c:
                    cand.append((L,n,H,C,sum(2**i for i in combo),[opts[i]['name'] for i in combo]))
        expected=[x[-1] for x in sorted(cand)[:3]] if h>sh or c>sc else [[]]
        actual=page.evaluate('([t,h,c,sh,sc])=>solve(t,h,c,sh,sc).map(x=>x.names)',[tasks,h,c,sh,sc])
        assert actual==expected,(tasks,actual,expected)
    assert not errors,errors
    assert not requests,requests
    print('PASS: Chromium inline HTML, UI 12 checks, 250 independent exhaustive comparisons, 0 JS errors, 0 HTTP requests')
    browser.close()
