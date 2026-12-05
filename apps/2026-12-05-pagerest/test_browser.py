from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#pages article').count()==5
    assert '2箇所 → 0箇所' in page.locator('#base').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    with tempfile.TemporaryDirectory() as t:
        dest=Path(t)/'out.csv'; d.value.save_as(dest); rows=dest.read_text().splitlines(); assert len(rows)==6 and rows[1]=='1,1,3,ok,4'
    page.locator('#cap').fill('1'); assert page.locator('#out').is_hidden(); page.locator('#run').click(); assert '配置できません' in page.locator('#error').inner_text()
    page.locator('#reset').click(); page.locator('#mode').select_option('even'); page.locator('#run').click(); assert 'p. 2' in page.locator('#pages').inner_text()
    page.locator('#gaps').fill('?, 0'); page.locator('#min').fill('1'); page.locator('#max').fill('1'); page.locator('#mode').select_option('single'); page.locator('#run').click(); assert '未確認' in page.locator('#pages').inner_text()
    page.locator('#gaps').fill('invalid'); page.locator('#run').click(); assert page.locator('#out').is_hidden() and page.locator('#error').inner_text()
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: set_content, sample, CSV download, input invalidation, infeasible, even start, unknown, invalid, reset, mobile width, zero page errors/HTTP requests passed')
