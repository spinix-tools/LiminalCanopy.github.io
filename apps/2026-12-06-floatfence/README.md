# FloatFence / 織物の浮き糸監査
2026-12-06 · MVP · 日本語UI

## ターゲット・選定理由
手織り作家、織物教室、テキスタイル学生、小規模工房。組織図の一単位では許容範囲でも、反復境界で長い浮きが発生する場合を検出する。
- 国内向け: Weave Designer https://play.google.com/store/apps/details?hl=ja&id=net.katayaki.app.weavedesigner （Google Play 1万+ダウンロード表示、全地域の値）。Bower https://asunder.co/ja/app/bower （日本語対応、無料枠・5,000円ライセンス）。
- 海外: WeaveDraft https://weavedraft.app/ 、Weave Patterner https://weave-patterner.com/guide/checks/ は浮き検査を既に提供。RのweaveDraft https://cloud.r-project.org/web/packages/weaveDraft/readme/README.html は図の端で浮き計数を打ち切ると明記。
- 差別化仮説: 組織図の編集全般ではなく、縦横の周期性を独立に指定し、有限図と周期図の監査差を表示する。表裏・経緯別、境界またぎと全同値線の無限浮きを報告する。競合に同等機能がないとは断定しない。市場規模・支払意思は未検証。
- 本会話の既存作品とGitHubのweaving / float / 織物コミット検索で直接重複なし。全ソース比較は未実施。

## 使い方
index.htmlをブラウザで開く。2〜64行・列の0/1組織図を貼り付け（1=経糸が表、0=緯糸が表）、マスをクリックして編集。横・縦の反復と許容交差数を設定する。超過位置、最大長、境界またぎを表示し、CSVと組織図TXTを保存。面フィルタは一覧・強調表示に適用、CSVは両面。入力は外部送信・永続保存しない。

## 実装・テスト
各行・列の同値連続区間を一度ずつ走査。周期線の全同値は無限扱い。走査はO(行×列)、報告の並べ替えは別。初期例: 単一図では超過0件、周期図では長さ4の超過2件（許容3）。
- `node test.cjs`: 長さ2〜10の全二値線×有限/周期、独立した3周期展開参照との照合4,088件。行列分類、64×64、不正入力、CSVも合格。
- `python test_browser.py`: Chromium/Playwrightで初期表示、反復・面切替、マス編集、無限浮き、不正入力、CSV/TXT実ダウンロード、390px幅を確認。JS例外・HTTP(S)要求0件。同一HTMLを直接ロードして検証。
- 実際の糸の長さ・強度、耳処理、織機での実現可能性、WIF入出力、他ブラウザ、実機試織は対象外・未検証。上限値はユーザー指定であり品質規格ではない。外部API・追加課金・個人情報収集なし。
