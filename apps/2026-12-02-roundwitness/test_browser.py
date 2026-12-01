from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert '27' in page.locator('#status').inner_text()
    assert page.locator('#standings tr').count()==6
    assert page.locator('#conditions tr').count()==9
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#focus').fill('3')
    assert page.locator('#save').is_disabled() and page.locator('#results').is_hidden()
    page.locator('#run').click()
    assert 'P3' in page.locator('#explain').inner_text()
    with page.expect_download() as dl: page.locator('#save').click()
    report=json.loads(Path(dl.value.path()).read_text())
    assert report['count']==27 and report['input']['focus']==3
    assert sum(report['stats'][2][k] for k in ('yes','maybe','no'))==27
    page.locator('#matches').fill('bad')
    page.locator('#run').click()
    assert page.locator('#save').is_disabled() and '不正' in page.locator('#status').inner_text()
    page.locator('#sample').click()
    assert '27' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('PASS: inline HTML, sample, focus change, invalidation, JSON download, invalid input, reset, 390px layout, zero JS errors / HTTP requests')
