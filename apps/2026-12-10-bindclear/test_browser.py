from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; remote=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#best').inner_text()=='200 mm'
    assert page.locator('#offset').inner_text()=='400 mm'
    assert page.locator('#table tr').count()==5
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#slide').fill('100')
    assert page.locator('#offset').inner_text()=='100 mm'
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(d.value.path().read_text()); assert data['selected']==100 and data['best']==400 and len(data['positions'])==5
    page.locator('#opt').click(); assert page.locator('#offset').inner_text()=='400 mm'
    page.locator('#gap').fill('201'); assert page.locator('#result').is_hidden()
    page.locator('#go').click(); assert '配置なし' in page.locator('#status').inner_text()
    page.locator('#work').fill('301'); page.locator('#go').click(); assert '確保できません' in page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('#best').inner_text()=='200 mm'
    page.locator('#seams').fill('1,1'); page.locator('#go').click(); assert '重複' in page.locator('#error').inner_text()
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not remote,(errors,remote)
    browser.close()
print('Chromium HTML content, slider, JSON download, reset, invalidation, impossible constraints, mobile, no external HTTP/JS errors: PASS')
