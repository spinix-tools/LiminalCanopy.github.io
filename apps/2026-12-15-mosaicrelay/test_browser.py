from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1050,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#buy').inner_text()=='0'
    assert int(page.locator('#opens').inner_text())>0
    print('sample',page.locator('#changed').inner_text(),page.locator('#opens').inner_text(),page.locator('#pos').get_attribute('max'))
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#next').click(); assert page.locator('#pos').input_value()=='1'
    page.locator('#prev').click(); assert page.locator('#pos').input_value()=='0'
    page.locator('#pos').evaluate("el=>{el.value=el.max;el.dispatchEvent(new Event('input'))}")
    assert page.locator('#board').inner_text()==page.locator('#after').inner_text()
    assert page.locator('#next').is_disabled()
    page.locator('#from').fill('AB'); page.locator('#to').fill('DA'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert page.locator('#buy').inner_text()=='1'; assert '不足分を先に' in page.locator('#shortage').inner_text()
    with page.expect_download() as d:page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['p']['buy']==[0,0,0,1]; assert data['p']['steps'][-1]['board']==['D','A']
    page.locator('#to').fill('AX');page.locator('#run').click();assert page.locator('#result').is_hidden();assert 'A〜D' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: sample, navigation, completion, invalidation, shortage, JSON, invalid input, reset, 390px, zero errors/HTTP passed')
