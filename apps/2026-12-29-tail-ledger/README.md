# Tail Ledger — 残響の蓄積 (2026-12-29)

## 対象・選定理由
DTM制作者、ミキシング学習者、ループ音楽制作者。BPMと音価からリバーブ時間を求める既存ツールはあるが、複数の過去打音が重なる定常残響を直接比較する設計支援に着目した。市場規模・購入意向は未検証。
- 日本: [DelayCalc BPM](https://apps.apple.com/jp/app/delaycalc-bpm-%E3%83%87%E3%82%A3%E3%83%AC%E3%82%A4-%E3%83%AA%E3%83%90%E3%83%BC%E3%83%96%E8%A8%88%E7%AE%97/id6776454466) はテールの次打への余裕も計算する。 [Sleepfreaks](https://sleepfreaks-dtm.com/dtm-mix-technique/reverb-teq/) は残響による輪郭・濁りの制御を解説。
- 海外: [Another Producer](https://anotherproducer.com/online-tools-for-musicians/delay-reverb-time-calculator/) はテンポ同期の残響時間を算出。 [Yamaha](https://hub.yamaha.com/proaudio/recording/reverb/) は残響が次のフレーズに重なる問題を解説。

## 差別化仮説・操作
index.html をブラウザで開く。16ステップの休符・通常打・強打を設定し、BPM、RT60、許容残響dBを入力。直前1打だけの場合と過去全打の最大残響を比較し、全打の直前で許容値を満たす最大の整数RT60（50〜8000ms）を逆算する。推奨値の適用、ステップ別グラフ、CSV出力、疎・密プリセット。外部ライブラリ・通信・録音・音源なし。

## モデル・限界
各打のエネルギー重み w=0,1,2、ステップ間隔 dt=15000/BPM ms、減衰率 k=ln(10^6)*dt/RT60。打 i の直前の定常エネルギーは sum(d=1..16, w[(i-d) mod 16]*exp(-k*d))/(1-exp(-16*k))。通常打1回の初期残響エネルギーを0dBとする。全打で単調増加するため整数二分探索が可能。4/4、一定テンポ、プリディレイなし、非相関エネルギー加算、無限周期定常状態。実際のリバーブ、周波数別減衰、位相、マスキング、聴感、試聴は対象外。小さな値は浮動小数点の下限で -Infinity dB となりうる。

## 検証
- node test.cjs: 400乱数ケース（200周期の直接加算による独立照合、推奨整数境界）と5異常入力テスト合格。
- python browser-test.py: Chromium HTML直接注入で画面操作、推奨適用、CSV実ダウンロードと内容、入力拒否、リセット、390px幅、HTTP通信なし・ページ例外なしを確認。環境制限で file:// 遷移は不可。他ブラウザ・実DAW・実聴は未検証。
- 初期例 120 BPM/1800ms/-24dB: 直前1打最大 -4.17dB、全過去打最大 -2.55dB、推奨312ms。
- 直近のBeat Budget、Band Ladder、Join Circuit、Comb Compass等とは目的が異なる。専用ブランチの apps 全一覧取得は失敗し、全件重複監査は未完了。
