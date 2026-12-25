from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844}); errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url))
    page.set_content(Path(__file__).with_name('index.html').read_text())
    page.click('#start')
    for i in range(24):
        answer=page.evaluate('queue[pos].read[0]') if i else '誤答'
        page.fill('#answer',answer);page.click('#submit');page.click('#next')
    assert '23/24' in page.locator('#score').inner_text()
    page.click('#retry');page.fill('#answer',page.evaluate('queue[pos].read[0]'));page.click('#submit');page.click('#next')
    assert '23/24' in page.locator('#score').inner_text() and 'Corrected: 1' in page.locator('#score').inner_text()
    assert page.locator('#retry').is_disabled()
    page.evaluate('window.print=()=>{}');page.click('#blank');assert page.locator('#paper td').count()==30;page.click('#key');assert 'いっぽん' in page.locator('#paper').text_content()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.click('#start');assert '0/0' in page.locator('#score').inner_text()
    assert not errors and not requests,(errors,requests)
    print('PASS: 24-question session, review, original score, worksheet/key, mobile width, reset, no JS errors or requests');b.close()
