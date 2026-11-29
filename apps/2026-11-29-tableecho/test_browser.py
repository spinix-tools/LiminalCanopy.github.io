from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#total').inner_text()=='4'
    assert page.locator('#changed').inner_text()=='2'
    assert page.locator('#issues').inner_text()=='1'
    with page.expect_download() as dl: page.locator('#save').click()
    assert json.loads(Path(dl.value.path()).read_text())['changed']==2
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    tests=[
      ('''<table><tr><th id="h">A</th><td id="x" headers="h">X</td></tr></table>''', '''<table><tr><th id="h">B</th><td id="x" headers="h">X</td></tr></table>''',1,0),
      ('<table><tr><th id="a">A</th><th id="b">B</th><td id="x" headers="a b">X</td></tr></table>','<table><tr><th id="a">A</th><th id="b">B</th><td id="x" headers="b a">Y</td></tr></table>',0,0),
      ('','<table><tr><td id="x" headers="h">X</td></tr></table><table><tr><th id="h">A</th></tr></table>',1,1),
      ('','<table><tr><th id="h">A</th><th id="h">B</th><td id="x" headers="h">X</td></tr></table>',1,1),
      ('','<table><tr><td id="x">X</td></tr></table>',1,1),
      ('','<table><tr><td id="x" headers="">X</td></tr></table>',1,1),
      ('','<table><tr><th id="h">A</th><td id="x" headers="h h">X</td></tr></table>',1,1),
      ('','<table><tr><td id="x" headers="x">X</td></tr></table>',1,1),
      ('','<table><tr><td>X</td><td id="d">Y</td><td id="d">Z</td></tr></table>',0,0),
      ('','<table role="presentation"><tr><td id="x">X</td></tr></table>',0,0),
      ('','<table><tr><th id="h" headers="p">A</th><td id="x" headers="h">X</td></tr></table>',1,1),
      ('','<table><tr><th id="h"></th><td id="x" headers="h">X</td></tr></table>',1,1),
      ('','<table><tr><th id="h"><img src="https://example.invalid/a" onerror="window.bad=1">A</th><td id="x" headers="h">X</td></tr></table><script>window.bad=1</script>',1,0),
    ]
    for a,b,c,i in tests:
        actual=page.evaluate('([a,b])=>compare(a,b)',[a,b]);assert (actual['changed'],actual['issues'])==(c,i),actual
    assert page.evaluate('window.bad===undefined')
    page.locator('#after').fill('x'*100001);assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '100,000' in page.locator('#message').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
    print('13 comparison cases passed; sample, JSON download, stale result, size limit, mobile, no page errors or HTTP requests passed')
