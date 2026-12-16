from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '不成立シート 1' in page.locator('#status').inner_text()
    assert page.locator('#rows tr').count()==6
    assert page.locator('#pick').input_value()=='5'
    assert '0.6 mm ＞ 上限 0.3 mm' in page.locator('#detail').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#fix').click(); assert '全シート成立' in page.locator('#status').inner_text()
    assert '5 / 6' in page.locator('#stats').inner_text()
    page.locator('#pick').select_option('1');assert '提案 0.3 mm' in page.locator('#detail').inner_text()
    with page.expect_download() as dl: page.locator('#csv').click()
    data=Path(dl.value.path()).read_text();assert len(data.strip().splitlines())==7 and 'sheet,front_left' in data
    page.locator('#step').fill('0');assert page.locator('#results').is_hidden();page.locator('#run').click();assert '刻みは正' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert '不成立シート 1' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close();print('PASS: HTML direct-load Chromium, examples, selector, actual CSV, invalidation, reset, 390px; 0 JS errors / HTTP requests')
