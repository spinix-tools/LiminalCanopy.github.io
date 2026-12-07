# WindingPatch / 複合パス方向監査
2026-12-07 · MVP · ブラウザ内完結。index.html を開く。

## 対象・選定理由
SVGアイコン制作者、DTP・看板制作担当者、フロントエンド開発者。複合パスを偶奇規則から非ゼロ規則へ移す際、穴が意図せず埋まる問題を扱う。市場規模・利用者数・支払意思は未検証。
- 国内: Adobe Illustrator の日本語複合パス解説（https://helpx.adobe.com/jp/illustrator/desktop/manage-objects/reshape-transform-objects/create-compound-paths.html ）と xtools.jp の輪郭反転ツール（https://xtools.jp/tools/svg-path-editor/ ）は作業需要の傍証。
- 海外: SVG Path Editor（https://github.com/Yqnn/svg-path-editor ）は個別サブパス反転、Linerium（https://linerium.com/ ）は塗り規則切替と反転を提供。
- 仕様: https://www.w3.org/TR/SVG/latest/painting.html#FillRuleProperty

## 差別化仮説
手動反転や単なる描画比較に対し、方向反転の全候補を調べ、塗り面積の不一致を最小化し、次いで反転数を最小化する。方向だけでは完全一致しない場合も残る差を明示する。SVG修正前のプリフライト用途。競合の全機能・優位性は未検証。既存506件のディレクトリ名と関連READMEを確認し、音声ループ、索引改版、CSSレイヤー案は既存との重複で不採用。全ソースの照合は未実施。

## 操作・実装
1行に1輪郭、整数の x,y を空白区切りで入力。軸平行の閉輪郭（自動閉鎖）、1〜10輪郭・合計120頂点・±10000。入れ子・重なりサンプルあり。各頂点のx/yで平面を分割し、セル内部の巻数が一定になることを利用する。最大1024方向集合を列挙し、不一致面積（境界線を除く）と反転数を辞書式に最小化。さらに同点なら最小ビットマスク。偶奇が奇数なら反転後も巻数は奇数なので、モデル上不足する塗りは生じない。図のセルをクリックすると巻数を確認できる。提案SVG・JSONを保存可能。曲線、斜辺、SVG文書取込、ストローク、変換、マーカー、加工機検証は対象外。完全一致は幾何学的面積についてのみ。入力は外部送信・保存しない。

## テスト結果
- `node test.cjs`: 独立単位セル参照計算200ケース、無効入力7例、入れ子・重なり・自己重複、10輪郭1024状態に合格。最初のテストで同点解の期待マスクを訂正（反転1件の最小マスクは1）。
- `python test_browser.py`: Chromium実HTML（set_content）、Canvasのネイティブ塗り判定932回との照合、SVG/JSON保存、セル選択、無効入力・旧結果無効化、390px横溢れなし。JS例外・HTTP要求なし。file URLや他ブラウザ、実素材での加工は未検証。
