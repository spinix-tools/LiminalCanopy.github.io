from pathlib import Path
import json
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('#metrics').inner_text().split()==['候補','5','未確認','2','全削除の元字幕','1','再使用の元字幕','1']
    assert page.locator('#save').is_disabled()
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.locator('#rows select').nth(0).select_option('keep')
    page.locator('#rows textarea').nth(0).fill('確認済みの文')
    assert page.locator('#rows select').nth(0).input_value()=='pending'
    page.locator('#rows select').nth(0).select_option('keep')
    page.locator('#rows select').nth(1).select_option('drop')
    assert page.locator('#save').is_enabled()
    with page.expect_download() as d: page.locator('#save').click()
    s=Path(d.value.path()).read_text(); assert '確認済みの文' in s and '削除された場面' not in s and s.count(' --> ')==4
    with page.expect_download() as d: page.locator('#report').click()
    j=json.loads(Path(d.value.path()).read_text()); assert sum(x['decision']=='drop' for x in j['rows'])==1
    page.locator('#cuts').fill('2 1');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '終了が開始以前' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(base/'mobile.png'),full_page=True)
    page.locator('#file').set_input_files({'name':'bad.srt','mimeType':'text/plain','buffer':b'\xff'});page.wait_for_timeout(200);assert page.locator('#status').get_attribute('class')=='error'
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: sample, review reset, SRT/JSON download, invalidation, invalid cut, 390px, invalid UTF-8, no page errors or HTTP requests')
