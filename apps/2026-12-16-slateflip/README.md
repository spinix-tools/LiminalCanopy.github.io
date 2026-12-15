# SlateFlip / 点字器の反転診断 (2026-12-16)

## 対象と選定理由
点訳ボランティアの初学者、特別支援教育の教員、福祉・図書館の研修担当者。日本点字図書館は小型点字器の裏面書きと練習表を紹介。米国APHも2024-02-13に鏡像セルの練習を解説。海外のBrailliacはGoogle Playで10万以上のダウンロードを表示（点字学習一般の実績であり、本機能の需要ではない）。
- 日本: https://www.nittento.or.jp/about/kids/braille4.html
- 海外: https://www.aph.org/blog/learning-to-braille-with-a-slate-and-stylus-pop-it-braille-basics/
- 競合: https://brailliac.com/ / https://play.google.com/store/apps/details?hl=en-US&id=com.lukeneedham.brailletutor
- 国内競合「ゆびてんじ」: https://shien-network.kanafuku.jp/use/apps/2022.html （2024-02-29更新、凹凸両面表示）
- 直接競合 Reading Braille: https://play.google.com/store/apps/details?id=com.ramorstudio.braille （2026-12-11更新、有料の鏡像書き練習）

## 差別化仮説・使い方
翻訳や正誤採点ではなく、マス順とセル内左右反転の4仮説を点単位のハミング距離で比較し、同点も報告する。実際の誤り原因の推定確定ではない。index.htmlを開き、読む面の点番号列（例 1 12 145 0 245、0は空白）またはUnicode 6点点字を設定。打つ面の物理位置をクリックし採点、裏返し結果・不足点・余分な点を確認、正解表示やJSON保存が可能。最大12マス。登録、外部通信、API、保存用サーバーなし。点字コードの翻訳はしない。既存710項目の名称、関連2件のREADMEを確認したが全ソース比較は未実施。

## 検証
`node test.cjs`: 全64セルの鏡像、全4096種の2セル対象（マス順のみ反転した解答）の4距離、反転往復、同点、入力検証、最大12マス合格。`python test_browser.py`: Chromiumで実HTMLをset_contentにより読込、ボタン操作、JSONダウンロード、入力エラー、同点、採点後の編集、390px幅確認。JS例外・HTTP要求0件。直接file URLは未試験。ブラウザ試験はPlaywrightと/usr/bin/chromiumを使用。

## 限界
一般的な凹面から打つ6点点字器の1行の左右反転のみ。凸面書き器、8点点字、自然言語変換、点字規則、触読性、紙や凸点の品質、実機・支援技術での操作、教育効果、市場規模・支払意思は未検証。ブラウザ操作は視覚的な研修補助としての試作。個人情報は入力不要。
