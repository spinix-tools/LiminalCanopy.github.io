# FoldRescue — 冊子の差し替え印刷 / booklet reprint planner
2026-12-13 MVP. Open `index.html` in a browser; no dependencies, account, network, or storage. 原稿ページ数、折丁サイズ、綴じ方向、冊数、全冊改訂ページ、個別冊子の不良ページを入力し、両面用紙単位の交換数・面付けPDFページ範囲・対象冊番号を計算。CSV保存と印刷に対応。

## 市場・選定
対象：ZINE・同人誌制作者、学校・小規模印刷担当、手製本愛好家。日本の[コピー本メーカー](https://tools.ketpass.jp/copybon/)と[SignaPrint](https://www.netflowers.co.jp/ios/signa-print/ja/)、海外の[Booklet Imposer](https://bookletimposer.com/)と[BookletMaker](https://bookletmaker.app/)は面付け作成を提供。既に刷った冊子の修正時に、改訂と個別不良を統合して必要な交換用紙だけを列挙する用途を差別化仮説とする。競合の公開説明を調査した範囲であり、市場規模・利用者数・支払意思・独自性の網羅確認は未実施。既存GitHubコミット検索 imposition/booklet/creep は各0件、apps一覧取得は失敗したため全作品との照合は未完了。

## モデル・制約
最大400原稿ページ・1000冊。全体1折丁または最大8/16/32頁の折丁、最終折丁は4の倍数まで末尾白紙補完。折丁順、外→内、表→裏の2面1用紙の面付け済みPDFを前提とし、原稿PDFの位置番号を使用。左右綴じは左右反転。全冊改訂と個別不良を用紙×冊番号の集合として統合する。用紙を丸ごと交換する前提で最少枚数。PDFそのものの読み込み・生成・回転・クリープ・別刷り表紙・白紙位置変更・実機印刷・製本済み冊子の解体は対象外。実際の面付けと試し刷りで照合すること。

## 検証
`node test.cjs`: 1600折丁/左右反転ケース、3交換計画ケース、9異常入力に合格。`python test_browser.py`: Chromium（file URLが制限されたためHTML直接読込）で初期結果・CSV実ダウンロード・入力変更時の無効化・不正入力・右綴じ・390px幅を確認、JS例外/HTTP要求0件。初期例は25枚全再印刷に対し13枚交換、12枚再利用。実機・他ブラウザ未検証。GitHub書き込みは専用ブランチの新規パスのみを使用。
