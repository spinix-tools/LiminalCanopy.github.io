from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#range').inner_text()=='1-2,5-6,9-12'
    assert page.locator('#extra').inner_text()=='12'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#binding').select_option('right')
    assert page.locator('#map tr').first.locator('td').nth(2).locator('.page').all_text_contents()==['1','12']
    page.locator('#revised').fill('999'); assert page.locator('#result').is_hidden()
    page.locator('#reset').click(); assert page.locator('#range').inner_text()=='1-2,5-6,9-12'
    with page.expect_download() as d: page.locator('#csv').click()
    lines=Path(d.value.path()).read_text(encoding='utf-8-sig').splitlines()
    assert len(lines)==5 and [x.split(',')[0] for x in lines[1:]]==['1','3','5','6']
    page.locator('#revised').fill(''); page.locator('#damaged').fill(''); assert page.locator('#csv').is_disabled()
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content, input, mirror, invalidation, reset, CSV download, empty, 390px, no JS errors / HTTP requests: passed')
