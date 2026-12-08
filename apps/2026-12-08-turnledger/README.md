# TurnLedger — カード織り回転監査 / Tablet weaving twist audit
2026-12-08 MVP。index.htmlをブラウザで開く。登録・通信・外部依存なし。

## 対象・選定理由・差別化仮説
カード織り愛好家、講師、工芸作家。国内では[市立伊丹ミュージアム](https://itami-im.jp/learning/1dayws-cardori/)の2026年1月講座（4,800円）、[木更津市](https://www.city.kisarazu.lg.jp/soshiki/shimin/chiikikouryucenter/nakago/2/10231.html)の連続講座、[Weavy](https://is.ocha.ac.jp/~yuki/weavy/index-j.html)の設計支援研究がある。海外では[Tablet Weaving Draft Designerの解説](https://www.tabletweavingintheoryandpractice.co.uk/2021/02/getting-most-from-tablet-weaving-draft.html)に純回転カウンター、[Twisted Threads](https://www.shelaghlewins.com/tablet_weaving/twt_patterns.php)に図案・織り進行支援、[TabletWeaver Studio](https://apps.apple.com/jp/app/tabletweaver-studio/id6813697109)にサブスクリプション型の設計機能がある。講座・製品の存在は定性的需要の兆候で、売上・市場規模ではない。
差別化仮説：純回転の計数自体は既存機能。指定した初期回転と許容値で、全群共通の周期開始位置を比較し、最初の超過段と完了反復数を可視化する。検索流入と講座での共有を狙う。同等機能の不存在・支払意思は未検証。GitHub既存535項目の名前、weaving/tablet weaving/カード織り/CardTurnのコミット検索、WarpPhase・HandWeave・RowWeaveのREADMEを確認。直接重複なし、全ソース照合は未実施。

## 使い方・計算
最大8群、各1〜64段のF/B列（同長）、1〜100反復。F=+1、B=-1の1/4回転単位。全共通開始位相を列挙し、超過までの段数最大、予定全体の最大絶対回転最小、開始位置昇順で順位付け。開始時点の超過も検出する。各群の純回転・4穴カードの向き復帰・初超過・履歴グラフ、CSV、印刷。初期例は元の第1段から初超過19段・最大18、上位の第5段から23段・最大16、制限内完了2/4反復は同じ。開始位置変更は模様をずらすため意匠の同等性は保証しない。物理張力、撚り、反転、スイベル、色柄、実織りの安全限界は扱わない。

## 検証
node test.cjs: 350生成入力、2402開始位相の独立文字列参照比較、固定・不正入力・最大8群/64段/100反復・CSV合格。python test_browser.py (Playwright/Chromium): 同一HTML直接読込、開始位置変更、CSV実保存、入力変更・不正入力・リセット、390px横溢れなし、JS例外・外部HTTP要求0件。file URL、他ブラウザ、印刷ダイアログ、実織りは未検証。直接Git通信はDNS制限で失敗。追加API課金・有料サービス・個人情報収集なし。
