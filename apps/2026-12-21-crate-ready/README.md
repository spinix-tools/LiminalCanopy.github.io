# CrateReady — 開梱順序プランナー
2026-12-21 / MVP v1.0

## 対象・選定理由・差別化仮説
展示会・舞台・小規模イベントの設営担当者。日本では[ハート・アンド・アート](https://h-and-a.co.jp/consumer/competition/)が開梱検品・搬入準備を実施、[eRIMS](https://e-rims.com/rims-4/art-gaiyo-2/)は箱の所在・内容管理を支援。[JPDA](https://www.jpda.or.jp/nihon-tsutsumu/flow02.html)は展示説明図の同梱を案内。海外では[Scan2List](https://scan2list.de/en/events/)が箱別機材リスト、[Showlist](https://showlist.app/event-packing-list-software)が搬入出照合、[ARTEM](https://www.artem.de/en)が展示設備・箱の管理を提供。[AIELの開梱ガイド](https://www.chebucto.ns.ca/Business/AIEL/Instruct/TechTips/Unpack.html)は設営順に箱を並べる必要性を明記。2026-12-21確認。需要の間接証拠であり支払意思は未検証。
差別化仮説：箱の中身を記録するだけでなく、複数箱を必要とする作業の準備完了時刻を計算し、重要度付き待ち時間を最小化する順序を返す。既存763項目名と関連5件のREADME冒頭を確認。PanelRepackは再梱包割当、BoothBalanceは撤収数量照合で、本作は開梱順の最適化。全ソース比較・同等競合の不存在証明は未実施。

## 操作・モデル
index.htmlをブラウザで開く。箱ID,分数（1〜15箱）と作業ID,重要度,必要箱ID…（1〜60作業）を入力し計算。IDは英数字・ハイフン・アンダースコア、分数と重要度は1〜1000の整数。現行は入力順。作業は全必要箱の開梱完了時に準備完了。評価値=sum(重要度×準備完了時刻)。集合Sに含まれる箱だけで準備完了する作業の重み総和W(S)を部分集合和で計算し、DP[S]=min_i(DP[S-i]+(W(S)-W(S-i))*time(S))で厳密最適化。例：76→53（30.3%減）、C→A→B。JSON・印刷対応。単一開梱担当、任意順、開梱済み内容は即使用可能、作業自体の時間や搬入制約なし。物理的な安全・実際の設営終了時刻は判定しない。匿名IDのみ、外部API・通信・登録・永続保存なし。

## テスト
- `node test.cjs`：250生成例の独立順列全探索、サンプル、異常入力8件、最大15箱60作業、特殊IDに合格。
- `python test_browser.py`：Chromium/PlaywrightでHTML挿入、入力変更、旧結果無効化、異常入力、JSON実ダウンロード、リセット、390px横溢れなし、JS例外・HTTP要求0を確認。直接file URL起動、実設営、他ブラウザ、印刷実出力、実需・収益性は未検証。
