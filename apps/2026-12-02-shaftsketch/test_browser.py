from pathlib import Path
import json, shutil
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.metric').inner_text()=='3 枚'
    assert '成立不能' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#budget').select_option('3'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '指定枚数で成立' in page.locator('#result').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['minimum']==3
    page.locator('#adopt').click(); assert '?' not in page.locator('#pattern').input_value()
    page.locator('#plain').click(); assert page.locator('.metric').inner_text()=='2 枚'
    page.locator('#edit button').first.click(); assert page.locator('#save').is_disabled()
    page.locator('#pattern').fill('bad'); assert page.locator('#edit button').count()==0
    page.locator('#run').click(); assert '入力してください' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    b.close()
print('PASS: actual HTML via set_content, input, budget, invalidation, JSON, adopt, cell edit, invalid input, mobile, zero JS errors/HTTP requests')
