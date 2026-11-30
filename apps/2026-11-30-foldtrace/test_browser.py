from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '最小: 1箇所' in page.locator('#summary').inner_text()
    assert page.locator('#candidate').input_value()=='9'
    assert page.locator('#slots .bad').count()==1
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#download').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['selected']==9 and data['a']['extra']==[['3',1]]
    page.locator('#candidate').select_option('0');assert page.locator('#slots .bad').count()>1
    page.locator('#observed').fill('? ? ? ?\n? ? ? ?\n? ? ? ?');assert page.locator('#result').is_hidden();page.locator('#run').click();assert '16候補' in page.locator('#summary').inner_text()
    page.locator('#observed').fill('<img src=x onerror=alert(1)>');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#result').is_hidden()
    page.locator('#binding').select_option('right');page.locator('#ideal').click();assert page.locator('#slots .bad').count()==0
    page.locator('#pages').fill('400');page.locator('#ideal').click();assert page.locator('#slots tr').count()==100
    page.set_viewport_size({'width':390,'height':844});page.locator('#sample').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Browser: sample, candidate, download, unknown, invalid, right binding, max 400, mobile, no errors/HTTP passed')
