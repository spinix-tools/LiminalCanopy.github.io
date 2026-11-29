from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1150,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert '未確定' in page.locator('#overall').inner_text()
    assert page.locator('#rows tr').count()==5
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#download').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['status']=='uncertain' and len(data['rows'])==5
    page.locator('#conflict').click(); assert page.locator('#overall').inner_text()=='適合不能'; assert '矛盾' in page.locator('#detail').inner_text(); assert page.locator('#summary').inner_text().endswith('未確定 2件')
    page.locator('#measured').fill('1,90\n2,10'); assert page.locator('#download').is_disabled(); assert not page.locator('#output').is_visible()
    page.locator('#run').click(); assert '単調' in page.locator('#error').inner_text()
    page.locator('#measured').fill('<img src=x onerror=alert(1)>,0'); page.locator('#run').click(); assert page.locator('#error').inner_text(); assert page.locator('img').count()==0
    page.locator('#demo').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, conflict, JSON download, invalidation, validation, inert input, mobile, zero page errors/HTTP requests passed')
    b.close()
