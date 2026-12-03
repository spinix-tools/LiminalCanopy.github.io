from pathlib import Path
from playwright.sync_api import sync_playwright
import json, shutil
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium') or None,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':920},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#status').inner_text()=='重複 1 / NG 1 / 未配置 0'
    page.locator('#repair').click()
    assert '2マス変更' in page.locator('#status').inner_text()
    assert page.locator('.edit').count()==2
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d:page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text())
    assert report['plan']['edits']==[12,18] and report['plan']['exact']
    page.locator('#apply').click()
    assert page.locator('#status').inner_text()=='重複 0 / NG 0 / 未配置 0'
    page.locator('#en').click()
    page.locator('#choices select').first.select_option('1')
    page.locator('#repair').click()
    assert '2マス変更' in page.locator('#status').inner_text()
    assert page.locator('.cell').nth(12).inner_text()=='C'
    page.locator('#grid').fill('AB\nA')
    assert page.locator('#repair').is_disabled()
    page.locator('#audit').click()
    assert '長方形' in page.locator('#error').inner_text()
    page.locator('#ja').click()
    page.locator('#repair').click()
    assert '違反0件' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium HTML via set_content, audit/repair, alternate answer, apply, JSON download, invalidation, Japanese sample, 390px; zero page errors or HTTP requests.')
