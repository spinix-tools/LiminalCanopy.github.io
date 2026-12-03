from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1000,'height':850},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((p/'index.html').read_text())
    assert '12 mm' in page.locator('#stats').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d:page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['maxShift']==12
    page.locator('#data').fill('100,100,0,0,0\n120,132,4,8,0\n130,118,4,8,1\n100,112,0,0,1')
    assert page.locator('#out').is_hidden()
    page.locator('#run').click();assert '成立不能' in page.locator('#msg').inner_text()
    page.locator('#data').fill('<script>');page.locator('#run').click();assert '整数' in page.locator('#msg').inner_text()
    page.locator('#demo').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not [u for u in requests if u.startswith(('http:','https:'))],(errors,requests)
    b.close()
print('PASS: Chromium sample, JSON download, locked/invalidation, invalid input, 390px width, 0 JS errors/HTTP requests.')
