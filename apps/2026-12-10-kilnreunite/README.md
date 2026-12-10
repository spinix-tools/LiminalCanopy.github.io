# KilnReunite — 焼成済みの蓋合わせ (2026-12-10)

## 対象・選定理由・差別化仮説
蓋物をまとめて制作する陶芸工房、教室、交換蓋の在庫を持つ作家。同型の完成品の蓋と器を組み直し、再利用候補を探す工程を支援する。国内では陶芸工房のカリキュラムが蓋と本体の合わせを扱い、陶芸.comが3種類の合わせ方を解説。海外ではClaybookが現物の合わせ方を、GlazecalcとMakerRatioが収縮・蓋寸法計算を提供する。需要の傍証であり、利用者数・支払意思・市場規模は未検証。差別化は焼成前の寸法設計でなく、焼成済み在庫の一対一最大割当と測定範囲による候補分類。無料公開から現物合わせの時間短縮を検証する。
- https://tougeikoubou.jp/Curriculum.html
- https://www.tougei.com/shop/pages/teapot_making.aspx
- https://claybook.studio/practice/throw-a-jar-and-matching-lid/
- https://glazecalcapp.com/shrinkage
- https://makerratio.com/pottery/clay-shrinkage-calculator/

## 起動・モデル
index.htmlをブラウザで開く。各側最大50行のID,種類,最小径mm,最大径mmを入力。落とし蓋のみ、同種類限定。誤差eは各測定の±幅。直径差範囲は [器min−蓋max−2e, 器max−蓋min＋2e]。許容範囲に包含なら◎、交差のみなら△、非交差なら×。0.1mm整数演算。増加路による二部グラフ最大マッチングで◎のみと◎△込みを別々に最大化。先着貪欲法との比較、未配分一覧、全候補表、JSON保存。初期例は先着1組、◎最大2組、◎△上限3組。△は実際の成立を保証しない。二つの最大案は別案であり、◎の個数を最大に保った拡張ではない。

## テスト
node test.cjs: 独立全列挙との1000照合、端点計算500照合、異常入力9件、50×50境界、初期例合格。python test_browser.py: ChromiumのHTML直接読み込み、初期例、JSON実ダウンロード、旧結果無効化、不正入力、候補ゼロ、リセット、390px表示、JS例外・HTTP要求0件を確認。実物、file URL、他ブラウザは未検証。

## 制限・重複確認
観測径範囲と誤差モデルに条件付けた結果。形状・深さ・反り・釉薬・嵌合は現物確認が必要。既存586項目の名前、ClayPair/LidMargin/FitLot/GlazePair/FitProof/PairBudget/StackCaliper/SkeinMatchのREADMEを確認。ClayPair/LidMarginの焼成前寸法設計とは異なる既存完成品の割当問題を採用。全既存ソース、競合全機能の比較は未実施。登録・外部通信・有料API・個人情報収集なし。
