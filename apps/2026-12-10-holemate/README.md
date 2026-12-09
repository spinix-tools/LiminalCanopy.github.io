# HoleMate — 縫い穴ペア設計 / Paired stitch-hole planner
2026-12-10 · MVP v1.0

## 対象・選定理由
レザークラフト愛好家、バッグ・財布の型紙制作者、教室。別々に穴をあける二部品の基点と穴数を対応させる作業に特化。国内の技法解説は角や終点に合わせるピッチ調整を扱い、国内外の型紙・間隔計算サービスも確認できる。需要の手掛かりであり、利用者数や支払意思は未確認。
- 日本：Leather Trail https://leather-trail.com/?p=612 、レザークラフト・ドット・ジェーピー https://www.leathercraft.jp/contents/school.jsp?id=9
- 日本の競合：HobbyCAD（型紙、穴の均等割り・固定ピッチ）https://shamoji-drive.com/hobby-cad/manual
- 海外：Leather Pattern House（各層の穴配置を含む型紙生成）https://www.leatherpatternhouse.com/learn/leather-stitching-hole-spacing 、Zatayat（単一直線の穴配分）https://zatayat.com/tools/leathercraft-patterns/stitch-hole-spacing 、Canadian Society for Creative Leathercraft（接合品質の基準）https://canadianleathercraft.org/documents/document-archive/governance/cscl-leathercraft-standards-2013/
- 差別化仮説：任意の二本の縫い線を複数の対応基点で分け、共通間隔数・ピッチ誤差・区間長差を別々に検査。既存の型紙ソフトを補完し、穴番号の対照表をCSVで持ち出せる。競合の全機能を調べたわけではなく、独占性は未確認。検索語「マチ 穴数 合わない」「leather stitch hole alignment」を想定。

## 操作とモデル
index.html をブラウザで開く。各行 A長さ,B長さ,固定間隔数（任意）、希望ピッチと許容値を入力し計算。両端を穴とする開いた縫い線。区間ごとに整数 n=1〜2000 の max(|A/n−p|,|B/n−p|) を最小化（同点は小さいn、浮動小数点許容差1e-12）。全区間独立なので全体最大誤差も最小。固定数はその制約内で評価。区間長差は別に判定。初期例は許容ピッチ差0.4mm、長差2mm、共通24間隔・25穴、最大誤差0.4mm。独立丸めでは1区間で穴数が合わない。最大30区間・60,001穴。CSV/JSON、模式図、印刷ボタン。外部通信、登録、追加API課金なし。

## 検証
`node test.cjs`: 500件の解析的参照解との照合、12固定・境界アサーション、8不正入力ケース合格。`python test_browser.py` (Playwright, /usr/bin/chromium): HTML直接読込、CSV/JSON実ダウンロードと照合、変更時無効化、固定数、異常入力、リセット、390px横溢れ、JS例外0・外部HTTP要求0を確認。file URLは環境ポリシーで拒否。印刷実行、実物、他ブラウザ、需要量・支払意思は未検証。

## 境界・重複
縫い線の弧長をユーザーが測り、基点を同じ順番で対応させる。伸縮・厚み・穴の形状・強度・既存穴位置・曲線の形状は未判定。CSVは弧長座標であり原寸型紙ではない。数値条件内でも実際の縫製成立を保証しない。過去会話、関連4語のコミット検索、mainとの差分先頭300ファイルを照合。apps全一覧取得は失敗し、全既存ソース比較は未実施。
