# RepeatFloat / 織りの浮き糸監査
2026-12-07 | MVP 1.0

## 対象・選定理由
手織り愛好家、教室、組織図設計者。完全組織を繰り返すと単独図の先頭・末尾の浮きが連結し、単独の最大長だけでは超過を見落とす場合がある。
日本語圏の関連需要: [Weave Designer](https://play.google.com/store/apps/details?hl=ja&id=net.katayaki.app.weavedesigner) はGoogle Playで1万以上のダウンロード（2026-12-07確認、世界累計で日本限定ではない）。[Bower](https://asunder.co/ja/app/bower) は日本語の織り設計・組織図編集を提供。
海外競合: [WeaveDraft](https://weavedraft.app/) と [Weave Patterner](https://weave-patterner.com/guide/checks/) は浮き糸検査を提供。[weaveDraft R](https://cran.rstudio.com/web/packages/weaveDraft/readme/README.html) は資料上、図の端で浮きの計数を終了する。
差別化仮説: 1リピート内の最長と周期反復時の最長を並べ、境界で新規超過する区間・無交錯を表裏別に特定する。一般の織り設計ツールを代替せず検査に特化。競合の全機能・市場規模・支払意思は未確認。既存会話のアプリとGitHub関連コミット検索（weaving/weave/float/織り/織物）では直接重複なし、apps全件は取得不可。

## 起動・仕様
index.htmlをブラウザで開く。外部ライブラリ、通信、登録、APIなし。2〜32行・列の0/1を入力し、許容連続数1〜64を選択。マス編集、2×2反復可視化、超過一覧、JSON出力。行は緯糸、列は経糸。1は表で経糸、0は表で緯糸。裏では逆。各行・列の同値連続区間を数え、周期モデルで端同士を連結。全区間が同値なら無交錯（∞、JSONではunbounded）。境界で新規超過とは、両端の有限区間は個別に許容内だが合算後に超えるもの。無交錯は別分類。サンプルでは単独最長2、反復最長4、新規超過4（許容3）。

## テスト・制限
- `node test.cjs`: 2〜10ビット全列挙×2モードの4088件、乱数行列300件、固定・不正入力9件合格。独立の各セル両方向走査で長さ・マークを照合。
- `python test_browser.py`: Chromium（Playwright、/usr/bin/chromium）でHTML直接読込、マス編集、サンプル、閾値変更、不正入力、JSON実ダウンロード、390px表示、32×32入力合格。ページ例外・HTTP要求0。file://は実行環境の管理者制限で未確認。
- 周期反復は理想モデルで、端処理・耳・糸密度・素材・織機制約は考慮しない。浮きの長さは交差点数であり物理的長さや引っ掛かりの保証ではない。WIF入出力、実織り、他ブラウザ、ユーザー評価は未検証。
