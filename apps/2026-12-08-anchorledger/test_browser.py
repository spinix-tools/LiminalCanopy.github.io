from pathlib import Path
from tempfile import TemporaryDirectory
import json
from playwright.sync_api import sync_playwright, expect
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#metrics strong').all_text_contents()==['1','1','3','0']
    page.select_option('#filter','new'); assert page.locator('#rows tr').count()==2
    with page.expect_download() as d: page.click('#export')
    data=json.loads(Path(d.value.path()).read_text()); assert len(data['rows'])==4
    # Browser DOM parser and URL semantics, including hostile markup and non-HTML assets.
    r=page.evaluate('''() => {const a=new Map([['index.html','<html id="root"><body id="body"><a href="docs/#%E6%97%A5">a</a><a href="docs/#dup">b</a><a href="docs/#legacy">c</a><a href="docs/#TOP">d</a><a href="docs/#:~:text=foo">e</a><a href="docs/#missing">f</a><a href="file.pdf#page=2">g</a><a href="file.pdf">h</a><a href="/outside.html">i</a><a href="https://example.com/">j</a><a href="docs/#%ZZ">k</a><a href="#root">l</a><a href="#body">m</a><a href="docs/?q=1#%E6%97%A5">n</a><a href="no.html">o</a><a href="docs/#%E6%97%A5">p</a><img src="https://example.com/a"><script>window.pwned=1</script><iframe src="https://example.com/b"></iframe><svg onload="window.pwned=2"></svg>'],['docs/index.html','<h1 id="日">a</h1><i id="dup"></i><i id="dup"></i><a name="legacy"></a>'],['file.pdf',null],['base.html','<base href="https://example.com/"><a href="x">x</a>']]);return [...audit(a,'/repo/').values()].map(x=>[x.href,x.status,x.count])}''')
    assert [x[1] for x in r]==['正常','曖昧: 重複アンカー','正常','正常','未検査: テキスト断片','欠落: アンカー','未検査: 非HTML断片','正常','未検査: 公開範囲外','未検査: 外部/特殊','未検査: URL形式','正常','正常','正常','欠落: ファイル','未検査: base'],r
    assert r[0][2]==2 and page.evaluate('window.pwned') is None
    # Input validation and baseline-less mode
    page.fill('#after','[]'); assert page.locator('#results').is_hidden(); page.click('#run'); assert '入力エラー' in page.locator('#message').inner_text()
    page.fill('#before',''); page.fill('#after',json.dumps({'index.html':'<a href="#x">x</a>'}));page.click('#run');assert page.locator('#metrics strong').all_text_contents()==['—','—','1','0']
    # Real folder import including an asset
    with TemporaryDirectory() as t:
        folder=Path(t)/'site';folder.mkdir();(folder/'index.html').write_text('<a href="asset.txt">ok</a>',encoding='utf-8');(folder/'asset.txt').write_text('asset')
        page.locator('#afterFiles').set_input_files(str(folder));expect(page.locator('#message')).to_have_text('読み込み完了。比較してください。');page.click('#run');assert page.locator('#metrics strong').all_text_contents()==['—','—','0','0']
    # Resolved, removed, existing, uncertain, duplicate counts, single-mode.
    assert page.evaluate('''() => {const m=(h,s,c=1)=>({source:'a',href:h,status:s,target:h,count:c});const a=new Map([['1',m('1','欠落: アンカー')],['2',m('2','正常')],['3',m('3','未検査: base')],['4',m('4','正常')],['5',m('5','欠落: ファイル')]]),b=new Map([['1',m('1','正常')],['3',m('3','欠落: ファイル')],['4',m('4','正常',2)],['5',m('5','欠落: ファイル')]]);const r=compare(a,b,true);return ['解消','削除リンク','未検査→問題','件数変化','既存問題'].every(x=>r.some(y=>y.change===x))}''')
    page.click('#sample'); page.select_option('#filter','changes');page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors
    assert not requests,requests
    browser.close()
print('PASS: sample, filter, JSON download, 16 resolution cases, duplicate counts, hostile HTML, invalid input, single snapshot, folder import, 5 change classes, 390px, 0 page errors, 0 HTTP requests')
