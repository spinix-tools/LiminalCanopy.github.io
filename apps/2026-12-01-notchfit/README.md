# NotchFit / 合印調整 (2026-12-01)

対象：紙型紙を使う洋裁作家、小規模パタンナー、服飾学生。袖付け等の縫い線を合印間で測り、裁断前に差の配分を検算する。国内では東レACSのパターンCADと洋裁の袖付け教材、海外では MPattern の Walk と Seamlint の長さ検査が関連需要を示す。市場規模・購入意向は未調査。

差別化仮説：合印間の長さを手入力し、Aの縫い線、Bの全長、固定合印を保持したまま、Bの区間差の下限・上限を満たすための最大合印移動量を最小化する。CAD不要。競合の全機能は未調査で独占性は主張しない。確認した直近アプリ（GlyphRoute、BendPack、PurgePath、CueSlack、OrderWitness、GridProof、CAA Lens、GatherGuard、CookieScope、LegendDrift）とは用途が異なる。対象リポジトリのコミット検索 kerf, seam allowance, embroidery, seam, notch, sewing, pattern, NotchFit は該当なし。ただし全実装の照合は未実施。

使い方：index.html をブラウザで開く。A/Bを同じ縫い方向に並べ、1行ずつ A長さ,B長さ,差の下限,差の上限,B終点固定(0/1) を mm で入力。末尾は常に固定。最大100区間、0.1 mm刻み。許容量を設定し計算、結果をJSONまたは印刷で保存。JSONは0.1 mm単位の整数。外部依存・通信なし。許容量超過案も参考として出力できる。

算法：各区間のB長さの整数閉区間と各合印の移動制限を累積位置へ変換。到達可能な整数位置は連続区間なので前向き伝播で可否を厳密判定。許容移動量を二分探索し、後向き復元する。最小化は最大絶対移動量のみ（総移動量は最小化しない）。布の伸縮、縫い代、曲線形状、合印移動の物理的可否、縫製品質は対象外。

検証：node test.cjs — 独立全列挙500件、既知例、不正入力5件、100区間の境界例に合格。サンプルB=100,120,100 mmを100,110,110 mmへ配分し、最大移動10 mm。python test_browser.py — ChromiumでHTMLをset_contentして表示・操作・JSON保存・許容超過・固定による成立不能・不正入力・リセット・390px横溢れなしを検証。JS例外・HTTP要求0件。環境のfile URL制限のためローカルファイル直接ナビゲーションは未確認。印刷実行・実物縫製は未検証。

参照（2026-12-01確認）：
- https://www.toray-acs.co.jp/products/creacompo2/pattern-magic2/
- https://www.youtube.com/watch?v=ca7DdI1U4dI
- https://www.mpattern.app/en/manual/editor/walk-seams
- https://github.com/kana001-bit/Seamlint
- https://dartsewing.com/
