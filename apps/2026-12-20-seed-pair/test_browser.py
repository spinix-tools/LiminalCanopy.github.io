from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '両側 p = 0.031250' in page.locator('#result').inner_text()
    assert '20.0 pt' in page.locator('#result').inner_text()
    page.locator('#confirmed').uncheck(); assert 'p値は表示しません' in page.locator('#result').inner_text()
    page.get_by_label('ペア1左の発芽数',exact=True).fill(''); assert '整数で入力' in page.locator('#result').inner_text()
    page.locator('#sample').click()
    with page.expect_download() as dl: page.locator('#export').click()
    assert '1,10,A,B,5,7,true,true' in Path(dl.value.path()).read_text()
    page.locator('#count').fill('16');page.locator('#generate').click()
    assert page.locator('#pairs tr').count()==16 and page.get_by_label('ペア1左の発芽数',exact=True).input_value()==''
    assert not page.locator('#confirmed').is_checked()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests, (errors,requests)
    print('Chromium: sample, gate, missing, CSV, 16 pairs, mobile, no JS errors or HTTP requests: PASS')
    browser.close()
