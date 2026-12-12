# SwapBatch / 色替えバッチ設計
2026-12-12 · MVP 1.0 · `index.html` をブラウザで開く（登録・外部依存なし）。

## 対象・選定理由
単一ノズルFDMプリンタでタグ・看板・小物を制作する個人メイカー、工作教室、小規模工房。日本語のAgate3D解説（2026-09-06更新）は同じ高さに別色の部位が存在する問題を説明。海外ではPrusaSlicerが層単位の交換を提供し、BambuLabのReddit投稿（2025-12-11）は複数部品の手動色替えに関する実際の困り事を示す。需要規模・支払意思は未検証。
- 国内向け: https://agate3d.com/ja/learn/3d-printing-manual-color-change-guide/
- 海外: https://help.prusa3d.com/article/color-change_1687?product=prusaslicer
- 海外利用者: https://www.reddit.com/r/BambuLab/comments/1pk03vi/multiple_different_color_objects_on_single_plate/
- 競合・代替: PrusaSlicer（交換層の設定・プレビュー）、OrcaSlicer（色指定・交換）、https://labs.themdcreations.com/tools/filament-painting （画像から色替えガイド生成）。

## 差別化仮説と操作
複数部品の層ごとの色を入力し、同時造形可能な組を全探索。バッチ数を最小化し、同数ならバッチ内交換回数を最小化する。色不問層・途中で終了する部品・1バッチ部品数上限を考慮。衝突の最初の層、色帯、交換開始層、JSON出力。既存スライサーを補完する事前計画。競合の全機能は未調査。入力例 `Tag-A | W:8 B:3`（色 W,K,R,B,G,Y,*、* は任意色）。1〜10部品、各500層。サンプル5部品は2バッチ・2交換、個別造形では4交換。最初の装填とバッチ間交換は計数外。

## テスト・限界
`node test.cjs`：独立した分割・色列全列挙200件、異常入力8件、最大10×500層・衝突境界に合格。`python test_browser.py`：システムChromiumでHTML直接読み込み、容量変更、旧結果無効化、JSON実ダウンロード、不正入力、リセット、390px幅、JS例外・外部HTTP要求0件。入力の収集・送信・永続保存なし。全層共通色・同一レイヤー番号・第1層開始の抽象モデル。配置面積、支持材、異種材料、色透過、パージ、実機制御、実印刷、他ブラウザは未検証。既存625ディレクトリ名と関連READMEを確認。PlateRiskは失敗リスク、PurgePathはパージ量、MeshLedgerはSTL差分であり目的が異なる。全ソース比較は未実施。
