from pathlib import Path
from playwright.sync_api import sync_playwright
import json, threading, http.server, functools
root=Path(__file__).resolve().parent
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
        errors=[]; external=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) and not r.url.startswith(f'http://127.0.0.1:{server.server_port}/') else None)
        page.set_content((root/'index.html').read_text())
        assert page.locator('#metrics .metric b').all_text_contents()==['6/7','1本','43cm'],page.locator('#metrics').inner_text()
        page.screenshot(path=str(root/'desktop.png'),full_page=True)
        page.locator('#stock').fill('30,1\n60,1'); page.locator('#links').fill('wide,25,60\nnarrow,25,30')
        assert page.locator('#output').is_hidden()
        page.locator('#go').click(); assert page.locator('#metrics .metric b').all_text_contents()==['2/2','0本','40cm']
        with page.expect_download() as d: page.locator('#save').click()
        r=json.loads(d.value.path().read_text()); assert r['result']['rows'][0]['length']==60 and r['result']['rows'][1]['length']==30
        page.locator('#links').fill('bad,30,20'); page.locator('#go').click(); assert page.locator('#output').is_hidden() and 'エラー' in page.locator('#status').inner_text()
        page.locator('#reset').click(); assert page.locator('#output').is_visible()
        page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.screenshot(path=str(root/'mobile.png'),full_page=True)
        assert not errors and not external,(errors,external)
        browser.close()
    print('PASS: Chromium direct HTML, default, input invalidation, reassignment, JSON download, invalid input, reset, 390px, no external requests/errors')
finally: server.shutdown()
