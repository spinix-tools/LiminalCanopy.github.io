# KilnMatch — 焼成後の蓋合わせ
2026-12-04 / MVP

## 対象と選定理由
陶芸工房、教室、蓋物の小ロット制作者。日本の蓋物販売例（https://dendentoubou.thebase.in/categories/7075785）と収縮計算ツール（https://calculatorbox.org/ja/t/clay-shrinkage-calculator/）は関連需要の手掛かり。海外の実作者は予備の蓋を作る方法を紹介（https://ceramicartsnetwork.org/pottery-making-illustrated/pottery-making-illustrated-article/Handmade-Modernism-256039）。競合 MakerRatio（https://makerratio.com/pottery/clay-shrinkage-calculator/）は蓋の成形寸法・クリアランスを計算。Claybook（https://claybook.studio/guides/clay-shrinkage-calculator.html）は収縮換算。市場規模・有料需要は未検証。

## 差別化仮説・使い方
index.html をブラウザで開く。焼成後の受け口内径と蓋外径を ID, 最小径, 最大径 の形式で入力（各60個、mm、小数2桁）。直径差の許容範囲を設定。差の区間 [器最小−蓋最大, 器最大−蓋最小] が完全に許容内なら確実、一部が重なるなら候補。各グラフで増加路による最大二部マッチングを計算し、同一部品を重複使用しない割当と未割当、全組合せ表、JSONを出力。初期例は確実2組、候補込み3組。数値は0.01mm単位の整数。入力は外部送信しない。

## 検証
node test.cjs: 300生成標本×2モードを独立全探索と照合、600比較合格。8不正入力拒否、精度・初期例・60×60合格。python test_browser.py: ChromiumのHTML直接読込、JSON実ダウンロード、編集時の結果無効化、文字列非実行、エラー、リセット、390px横溢れなし、JS例外・外部HTTP要求なし。テストはローカル同梱。

## 制限
円形・同形式のはめ込み蓋の直径のみ。範囲は独立な不確かさのモデルで、異なる方向の実測径をそのまま保証に使えない。反り、深さ、釉薬、回転、実物の適合、他ブラウザ、収益性は未検証。候補最大案は確実最大案を含むとは限らない。実物で確認すること。既存会話作品と関連6語のコミット検索で直接重複なし、apps全一覧は取得不可。網羅的な独自性は未確認。
