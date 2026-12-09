# CVGuard — DCC address change audit
2026-12-10 / v1.0 / offline single HTML

対象: DCC鉄道模型の利用者、クラブ、複数車両を管理する工作愛好家。
選定理由: CV29は複数の設定を同じバイトで管理するため、アドレス変更時に他の設定を誤変更し得る。国内にも具体的な設定資料があり、海外には専用計算機やメーカーの解説がある。検索流入・クラブ内共有が仮説であり、利用者数・支払意思は未調査。

- 国内: Web Nucky https://nucky.net/diy-dcc/one-coin-dec-x/cv-conf/
- 海外: TCS https://docs.tcsdcc.com/wiki/DCC_Decoder_Addressing
- 競合: Trackside Prints https://trackside-prints.com/dcc-cv29-calculator （ビット・アドレス計算）、NCE https://ncedcc.zendesk.com/hc/en-us/articles/200537669-CV29-Explained （ビット解説）、JMRI DecoderPro（実機設定・ロスター管理）。
- 差別化仮説: 計算そのものではなく、変更前4値を保存した計画、非対象ビット・非対象アドレスバンクの保持、読戻し全4値の照合、複数車両の主アドレス重複検査を一画面で行う。競合に同機能がないことまでは未確認。
- 重複: hourly-app-lab の apps 571項目の名称と CV29 / DCC decoder / CVGuard / decoder address のコミット検索を確認。直接一致なし。全ソース比較は未実施。YardGaugeは線路寸法・入換手順で別用途。

## Usage
Open index.html. No server, external library, account or API required.
1行1台 (最大30台): ID,CV1,CV17,CV18,CV29,S/L,新アドレス[,読戻CV1,CV17,CV18,CV29]。
IDは匿名ラベル、読戻し未確認は ?。全4値の一致・差異・確認不足を区別。JSONをローカルに保存できる。入力は永続化・送信しない。

## Model / limitations
短縮1–127、拡張128–9983という保守的な範囲を採用（機種依存）。CV17=192+floor(address/256), CV18=address%256。CV29のbit5のみを変更し、他ビットを保持する。非対象アドレスバンクは変更しない。重複は入力中の有効な主アドレスのみ、計画上の判定。実機への書込や書込順序、CV19・機種ごとの制限・非対応ビットの動作・走行成功は保証しない。機器の説明書を優先。

## Tests
- `node test.cjs`: 512/512 CV29ビット保持、9856/9856拡張・127/127短縮往復、サンプル・重複・不完全読戻し・30台上限、12/12不正入力、合格。
- `python test_browser.py`: Chromium（Playwright、/usr/bin/chromium）でHTML直接読込、サンプル、ビット着色、JSONダウンロード、入力変更時無効化、エラー、リセット、390px幅、合格。JS例外0・HTTP要求0。通常file URL起動・実機・他ブラウザ未試験。
- Sample: 2 match, 1 mismatch, 1 pending; planned address L:1234 duplicated by A/B.
