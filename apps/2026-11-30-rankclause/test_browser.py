from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '順位差 2' in page.locator('#summary').inner_text()
    assert page.locator('#matrix button').count()==36
    page.locator('#matrix button').last.click()
    assert '5–5' in page.locator('#detail').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert len(data['scenarios'])==36 and data['current']['changes']==['A','B']
    page.locator('#matches').fill('A,B,1,0\nB,A,1,0')
    assert page.locator('#save').is_disabled() and page.locator('#matrix button').count()==0
    page.locator('#run').click(); assert '重複' in page.locator('#error').inner_text()
    page.locator('#teams').fill('<img src=x onerror=alert(1)>\nB')
    page.locator('#matches').fill('');page.locator('#cut').fill('1');page.locator('#run').click()
    assert page.locator('#standings img').count()==0
    page.locator('#sample').click()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    b.close()
print('Browser passed: inline HTML, score matrix, JSON download, invalidation, duplicate rejection, safe text rendering, 390px layout; 0 JS errors / HTTP requests.')
