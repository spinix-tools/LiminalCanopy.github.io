from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1120,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '4 データセル' in page.locator('#summary').inner_text()
    assert '不存在ID: missing' in page.locator('#issues').inner_text()
    page.get_by_role('button',name='R3C3 140',exact=True).click()
    for label in ['R1C2 2026年 #year','R2C3 下期 #q2','R3C1 東日本 #east']:
        page.get_by_role('checkbox',name=label,exact=True).check()
    page.locator('#confirm').click()
    assert '1 確認済み / 1 確認済み要対応' in page.locator('#summary').inner_text()
    assert '不足: R1C2 2026年 #year' in page.locator('#compare').inner_text()
    assert page.locator('#grid button.missing').count()==1
    with page.expect_download() as dl: page.locator('#save').click()
    report=json.loads(dl.value.path().read_text()); assert len(report['review'])==1 and len(report['review'][0]['missing'])==1
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    cases=[('<table><tr><th id="a">A</th><td headers="a">B</td></tr></table>',[]),('<table><tr><th id="a">A</th><td headers="a a z">B</td></tr></table>',['重複参照: a','不存在ID: z']),('<table><tr><th id="a">A</th><td id="b" headers="b">B</td></tr></table>',['同じ表の th ではない: b']),('<div id="a"></div><table><tr><th id="a">A</th><td headers="a">B</td></tr></table>',['曖昧ID: a']),('<table><tr><th id="a" headers="a">A</th><td>B</td></tr></table>',['自己参照: a']),('<table><tbody><tr><th rowspan="0" id="a">A</th><td>B</td></tr><tr><td>C</td></tr></tbody></table>',[])]
    for html,expected in cases:
        result=page.evaluate('(s)=>parse(s)',html)
        assert [e for c in result['cells'] for e in c['errors'] if not e.startswith('重複ID:')]==expected
    for html in ['<table></table>','<table><tr><td><table><tr><td>x</td></tr></table></td></tr></table>','<table><thead><tr><th rowspan="2">a</th></tr></thead><tbody><tr><td>b</td></tr></tbody></table>']:
        assert page.evaluate('(s)=>{try{parse(s);return false}catch{return true}}',html)
    # Inert parsing, invalidation, no external loads
    page.locator('#source').fill('<table><tr><th id="a"><img src="https://example.com/p" onerror="window.pwned=1">A</th><td headers="a">B<script>window.pwned=1</script></td></tr></table>')
    assert page.locator('#save').is_disabled()
    page.locator('#scan').click(); page.wait_for_timeout(150)
    assert not page.evaluate('window.pwned')
    assert not errors and not requests,(errors,requests)
    # generated rectangular grids, exact references and coordinates
    assert page.evaluate('''()=>{for(let n=1;n<=12;n++)for(let m=1;m<=12;m++){let s='<table><tr>'+Array.from({length:m},(_,j)=>'<th id="c'+j+'">H</th>').join('')+'</tr>';for(let i=0;i<n;i++)s+='<tr>'+Array.from({length:m},(_,j)=>'<td headers="c'+j+'">D</td>').join('')+'</tr>';let p=parse(s+'</table>');for(let a of p.cells.filter(a=>a.tag==='td'))if(a.refs.length!==1||a.refs[0]!==a.c||p.grid[a.r][a.c]!==a.key)return false}return true}''')
    print('PASS: 6 reference cases, 3 rejected structures, 144 generated grids, selection/confirmation/download, invalidation, inert HTML, 390px layout; 0 page errors / 0 HTTP requests')
    browser.close()
