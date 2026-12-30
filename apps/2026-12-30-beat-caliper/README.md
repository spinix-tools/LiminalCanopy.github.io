# Beat Caliper — うなり定規
2026-12-30 / MVP. index.html をブラウザで開く。依存・登録・外部通信なし。

## 対象・市場・差別化仮説
合唱・吹奏楽・弦楽器の奏者、指導者、音響教育。日本のTonicaは純正律・平均律の練習、海外のHarmonizeとBeat-Less Tuningはうなりを聴く練習を提供。Interval RecognitionはGoogle Playで10万+ダウンロード（2026-12-30表示、関連市場の傍証）。本作は音程認識や純正への調整ではなく、特定の倍音対の差をcentとHzで双方向変換し、音域を変えたときの同一cent・同一Hzの違いを教材にする。競合の全機能、需要規模・支払意思は未確認。
- https://apps.apple.com/jp/app/tonica-%E3%83%8F%E3%83%BC%E3%83%A2%E3%83%8B%E3%83%BC%E3%81%AE%E3%83%88%E3%83%AC%E3%83%BC%E3%83%8B%E3%83%B3%E3%82%B0/id1003005644
- https://apps.apple.com/us/app/ear-pitch-trainer-harmonize/id965614965
- https://www.youtube.com/watch?v=El4SwqdXyRs （説明文のみ確認）
- https://play.google.com/store/apps/details?id=uk.co.marchantpeter.intervalrecognition

## 操作・モデル
下音65〜880 Hz、6音程、純正比から±100 centまたは符号付きHz差。純正比p:q、下音f、上音gとして、倍音差d=qg-pf、cent=1200 log2(qg/pf)。音域半分・同じ・2倍で比較（比較表の周波数・逆算centは入力範囲外も表示）。等振幅二正弦波の包絡線|cos(πdt)|、倍音対・各6倍音の複合音・純正比試聴、CSV。差0ではうなりなし。実音の非整数倍音・振幅・共鳴・音響環境は対象外。図は有限点サンプリングの模式図。音源は合成のみ。個人情報収集・有料APIなし。

## 検証
node test.cjs: 210条件の往復・音域比較と固定6検査に合格。python test_browser.py: ChromiumでHTML直接注入、390px幅、逆算、平均律、音声スケジューリング・停止、CSV実ダウンロード、不正入力、初期化、横溢れ・JS例外・HTTP要求なしを確認。初回テストの平均律五度の符号の誤り（期待値）を修正し再合格。実聴・他ブラウザ・教育効果・市場性は未検証。

重複監査: 専用ブランチapps一覧と関連README9件確認。ペダル案はPedal Cartographer等と重なるため棄却。Comma Ledgerは和音進行の純正律根音最適化、Tuning Relayはギター持ち替え計画。本作は倍音のHz差と音域の関係。全コード比較は未実施。
