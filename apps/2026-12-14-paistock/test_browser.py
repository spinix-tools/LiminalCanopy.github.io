import json, pathlib
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1150,'height':900},accept_downloads=True)
    errors=[];external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text().replace('<script src="core.js"></script>','<script>'+(root/'core.js').read_text()+'</script>'))
    assert '136 / 136' in page.locator('#stats').inner_text()
    assert '9索 × 1' in page.locator('#result').inner_text()
    assert '再利用\n3枚' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'))
    with page.expect_download() as d: page.locator('#save').click()
    obj=json.loads(pathlib.Path(d.value.path()).read_text());assert sum(x['count'] for x in obj['result']['purchases'])==1
    page.locator('#compatible').uncheck();assert '外部から補充\n4枚' in page.locator('#result').inner_text()
    page.locator('#c0_0').fill('');assert page.locator('#save').is_disabled();assert '未確定' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.locator('#c0_0').fill('-1');assert page.locator('#save').is_disabled();assert '整数' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.locator('#mode0').select_option('3');assert page.locator('#red00').is_disabled();assert '108' in page.locator('#stats').inner_text()
    page.locator('#clear').click();assert '111' in page.locator('#stats').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#zero').click();assert '74' in page.locator('#stats').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'))
    assert not errors,errors;assert not external,external
    browser.close();print('PASS: sample, JSON download, compatibility, unknown, invalid, 108 profile, reset, spare zero, mobile width; JS errors=0, external requests=0')
