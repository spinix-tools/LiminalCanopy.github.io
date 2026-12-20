from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((Path(__file__).parent/'index.html').read_text())
    page.locator('#sample').click()
    assert page.locator('#details tr').count()==3
    assert page.locator('#stats strong').all_text_contents()==['3','2','13','4']
    page.locator('#top').fill('4');page.locator('#left').fill('6');page.locator('#bottom').fill('4');page.locator('#right').fill('7');page.locator('#add').click()
    assert '不一致' in page.locator('#notice').inner_text()
    page.locator('#bottom').fill('5');page.locator('#add').click()
    assert page.locator('#stats strong').all_text_contents()[1]=='3'
    page.locator('#top').fill('0');page.locator('#add').click()
    assert page.locator('#error').inner_text() and page.locator('#details tr').count()==3
    box=page.locator('#board').bounding_box();page.locator('#board').click(position={'x':box['width']*.88,'y':box['height']*.88})
    assert page.locator('#top').input_value()=='8' and page.locator('#left').input_value()=='11'
    page.locator('#add').click();assert page.locator('#details tr').count()==4
    page.locator('#details tr').last.get_by_text('削除').click();assert page.locator('#details tr').count()==3
    with page.expect_download() as d:page.locator('#download').click()
    assert '不足ピース位置メモ' in Path(d.value.path()).read_text()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not [u for u in requests if u.startswith(('http:','https:'))],(errors,requests)
    page.on('dialog',lambda d:d.accept());page.locator('#rows').fill('100');page.locator('#cols').fill('100');page.locator('#resize').click();assert page.locator('#details tr').count()==0
    browser.close()
print('PASS: HTML insertion, sample, editing, mismatch, invalid input, canvas selection, deletion, TXT download, 390px viewport, 100×100 reset; no JS errors or HTTP requests')
