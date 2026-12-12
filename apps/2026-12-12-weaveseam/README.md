# WeaveSeam — 織りの反復境界監査 / Repeat float inspector
2026-12-12 / v1.0

## 対象・選定理由
手織り作家、織物教室、テキスタイル学生。反復単位内で短い浮きでも、隣接する反復単位との接続で長くなる。試し織り前の確認を支援する。市場規模・支払意思は未測定。

## 市場・競合（2026-12-12確認）
- 日本向け: [Weave Designer](https://play.google.com/store/apps/details?hl=ja&id=net.katayaki.app.weavedesigner) は組織図編集・プレビュー・PDF、Google Play表示は1万+ダウンロード（世界合計で日本の数ではない）。[Bower日本語版](https://asunder.co/ja/app/bower) はWIF・組織図編集・綜絖最適化を提供。
- 海外: [WeaveDraft](https://weavedraft.app/) は最長浮きの検査、[Handweaving.net](https://www.handweaving.net/) は7.7万超の組織図と反復ツール、[weaveDraft R](https://cran.csiro.au/web/packages/weaveDraft/index.html) は2026-11-08公開の構造分析パッケージ。
- 仮説: 単体と周期反復の違反開始点を並列表示し、境界超過箇所と一マス反転の改善を可視化する補完ツール。競合が同機能を持たないことは未証明。既存GitHubコミットの weaving / weave / float length 検索は各0件。apps一覧取得は失敗し、全件照合は未実施。

## 操作・仕様
index.html をブラウザで開く。0/1の矩形（2〜24行・列）、許容長1〜24を指定し検査。1は経糸が表、0は緯糸が表。行列の同値連続を表裏別に扱う。違反開始点は長さk+1の同値窓の開始位置（浮きの本数ではない）。周期モデルでは開始位置を原図内に限定し、全同値の行・列は無限とする。境界超過は窓が端を越えるもの。2×2プレビュー、セル編集、改善上位5候補、Undo、JSON保存。JSONでは無限をunboundedと表す。単一反転候補は違反開始点の減少で順位付けし、大域最適化ではない。織機の綜絖制約、糸密度・素材・実織り、WIF、他ブラウザは未対応または未検証。入力の外部送信・API・課金・アカウントなし。

## テスト
`node test.cjs`: 独立参照5,920検査、256候補順位比較、9異常入力、24×24境界、全合格。
`python test_browser.py`: システムChromiumにHTMLを直接読み込み、編集・候補適用・Undo・反復表示・JSON実ダウンロード・異常入力・無限浮き・390px幅を検査、全合格。JS例外・外部HTTP要求0。Python PlaywrightとChromiumはテスト用（実行アプリには不要）。
サンプル: 許容長3、単体違反0、反復違反4（全て境界超過）、最長2→4。候補適用で4→3。
