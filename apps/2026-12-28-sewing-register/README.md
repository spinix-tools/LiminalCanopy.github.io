# Sewing Register / 綴じ穴照合
2026-12-28 · MVP v1.0

**対象**：手製本作家、製本教室、小規模工房。複数の折丁にある実測穴位置を、基準の穴位置に照合する。

**選定理由・差別化仮説**：穴位置を均一にする道具やテンプレートは国内外に存在する。新規テンプレートの作成ではなく、既にある穴を基準と一対一で照合し、許容範囲内の対応数を最大化、同数なら絶対ずれ合計を最小化する。対応しない両側の穴を明示する。商業需要の規模・購入意向は未検証。

市場調査（2026-12-28）：
- 日本：手製本の穴あけテンプレート https://cottala-becco.com/bookbinding/ ；修理の原則 https://www.lib.pref.saitama.jp/guide/hozon/gizyutu.html
- 海外：iBookBindingの治具 https://store.ibookbinding.com/products/v-shaped-punching-tool-for-bookbinding-50312 ；JforFのテンプレート生成 https://tools.jforf.pro/en/tools/bookbinding-hole-template/ ；PaperSpine https://apps.apple.com/us/app/paperspine/id6829133965

**使い方**：index.html をブラウザで開く。高さ・許容差・基準位置・折丁ごとの実測を天からのmmで入力し照合。図と未対応位置を確認しJSON保存。単体HTML、外部ライブラリ・通信・永続保存なし。JSONの数値単位は0.1 mm整数。最大100折丁、各40穴。順序を保つ動的計画法（同数なら絶対差合計を最小化）。最適解が複数ある場合は一例を表示し、個々の対応の一意性を保証しない。

**検証**：`node test.cjs` → 4,107ケース合格（5位置の部分集合全組合せ×4許容差=4,096、順序制約なしの独立全探索と照合；固定・不正・境界11）。ChromiumのHTML直接挿入（file:// は環境ポリシーで拒否）で初期表示、絞り込み、JSON実ダウンロードと内容、変更時の無効化、不正入力、リセット、390px幅、JS例外・HTTP通信なしを確認。

**重複・制約**：直近の会話内10案と機能が異なる。専用ブランチ存在確認済み、apps一覧取得失敗、既定ブランチのbookbinding / sewing stations / punching検索は0件。全過去案の重複排除は未完了。穴の健全性、折丁の向き、縫い方、紙の強度、修復の妥当性は判定しない。現物検証・他ブラウザは未実施。測定値の照合のみで穴あけや修復の指示をしない。
