from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text()); assert page.locator('.stat b').all_text_contents()==['25','13','12']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#csv').click()
    csv=Path(d.value.path()).read_text(encoding='utf-8-sig'); assert '1,1,1,"1-2",16,1,2,15,5,"1-5"' in csv
    page.locator('#revised').fill('19'); assert page.locator('#csv').is_disabled(); page.get_by_role('button',name='計算する').click(); assert '番号' in page.locator('#error').inner_text(); assert page.locator('#csv').is_disabled()
    page.locator('#sample').click(); page.locator('#bind').select_option('right'); page.get_by_role('button',name='計算する').click(); assert page.locator('.sheet').first.locator('.page').all_text_contents()==['1','16','15','2']
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external); browser.close(); print('Chromium: sample, CSV download, invalidation, invalid input, RTL, 390px layout; 0 page errors, 0 HTTP requests')
