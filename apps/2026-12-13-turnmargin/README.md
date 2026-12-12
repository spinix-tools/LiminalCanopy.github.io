# TurnMargin v1.0 — 譜めくり余裕設計
2026-12-13 / 日本語 / 単一HTML・オフライン

## 対象・市場仮説
楽譜浄書者、編曲者、吹奏楽・室内楽の演奏者。国内の楽譜浄書サービスと吹奏楽向けの譜めくり解説は具体的な作業需要を示す。海外のAmerican Composers AllianceとJW Pepperも読みやすい譜めくりを推奨している。Doricoはページ区切りを編集でき、forScoreは演奏中の自動めくりを提供する。TurnMarginは固定した段順序のまま、見開きの左右と実際に使える休止時間を考慮し、ページ数別に不足回数・秒数を厳密比較する事前計画ツール。需要の規模、独自性の網羅確認、支払意思は未検証。

調査先（2026-12-13確認）:
- 国内実務: https://ymdmusic.jp/scoreprod/smp
- 国内譜めくり解説: https://www.torafueya.net/%E5%90%B9%E5%A5%8F%E6%A5%BD%E3%81%8A%E5%BD%B9%E7%AB%8B%E3%81%A1tips/%E7%AC%AC%EF%BC%93%E7%AB%A0-%E6%A5%BD%E8%AD%9C%E3%81%AE%E5%9F%BA%E7%A4%8E%E7%9F%A5%E8%AD%98/
- 海外ガイド: https://composers.com/pages/score-preparation-guidelines
- 出版チェック: https://myscoresupport.jwpepper.com/support/solutions/articles/61000291405-engraving-tips
- 競合: https://www.steinberg.help/r/dorico-pro/6.2/en/dorico/topics/setup_mode/setup_mode_layouts_c.html
- 競合: https://forscore.co/kb/autoturn/

## 使用方法と仕様
index.htmlをブラウザで開く。段間の使用可能秒数（0〜120、小数1桁、最大99境界）を入力し、1ページの最大段数（1〜12）、必要秒数、閲覧形式、開始面、追加ページの許容数（0〜4）を指定して比較。空欄は1段。見開きは右ページ終端のみ、単ページは全終端でめくる（曲末除外）。動的計画法で不足回数、合計不足秒、ページ数、空き段数二乗和の順に最小化する。JSONは時間を0.1秒単位の整数で保存。初期例は4ページ・不足2回/8秒から5ページ・不足0回へ改善。

## 検証
- `node test.cjs`: 600小規模ケースを独立全列挙、1,458ページ数別比較、10不正入力、初期例と1/100段の検査に合格。
- `python test_browser.py`: Python PlaywrightとシステムChromium（/usr/bin/chromium）が必要。再計算、リセット、JSONダウンロード、異常入力、閲覧形式切替、390px幅、JS例外・HTTP要求なしを確認。
- apps一覧取得失敗。関連コミット5語は各0件。会話内の既存作品とは異なるが全既存ソースの照合は未完了。

## 限界
使用可能時間は手入力。段の高さは同一と仮定し、段途中・反復・テンポ推定・PDF/MusicXML入出力・実際の製本や演奏での検証は未対応。最適性は指定モデルの範囲内。外部API、課金、個人情報収集、外部送信なし。
