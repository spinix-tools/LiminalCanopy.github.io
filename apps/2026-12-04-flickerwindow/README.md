# FlickerWindow / 混合照明シャッター計画
2026-12-04 · MVP · index.html をブラウザで開くだけ。登録、外部依存、外部通信、追加API課金なし。

## 対象・選定理由
動画制作者、舞台・展示撮影者、撮影助手。日本では東西の電源周波数が異なり、LEDの高周波明滅も問題になる。ニコンの解説（2026-11-02更新）https://nij.nikon.com/support/faq/products/article?articleNo=000060992 、ソニーの高周波解説 https://support.d-imaging.sony.co.jp/support/ilc/flicker/01/ja/ 。海外の関連競合は Tools for Film https://www.toolsforfilm.com/tools/flicker-free-shutter 、Studio FLF https://flf.studio/tools/shutter-speed-180-degree-rule-flicker-free-calculator/ 、CineMath https://www.cinemath.app/guides/camera/shutter-angle 。主に単一電源周波数の候補計算。公開機能に基づく定性調査であり、市場規模・支払意欲・競合全機能は未検証。

## 差別化仮説・操作
複数の明滅周波数（最大12光源）、正弦波と矩形PWMを混在させ、露光時間ごとの最悪位相における平均光量からの絶対偏差を個別に計算。角度の離散候補を全探索し、許容内なら希望角に最も近い候補、なければ最大偏差最小の候補を提示。全候補JSON出力。周波数は実際の明滅Hzを手入力し、光源間の位相や配光を推測しない。正弦波は |sinc(pi*f*T)|×変調深度、PWMは完全周期を除いた余りと点灯区間の重なりの上下限を利用。変動率は平均基準で100%を超えることもある（バーは100%で上限、許容設定0〜100%）。実機設定・周波数揺れ・高調波・走査時間・フレーム間同期・実画像は未検証。実際のフリッカー低減を保証しない。

## 検証
node test.cjs: 独立数値積分・位相サンプリングで正弦波200例とPWM200例（許容誤差0.08/0.8ポイント）、固定境界、順位、異常入力7例に合格。デモは24fps・100/120Hz正弦波・90〜270°・0.1°刻み：180°の最大12.73%、最小6.00%（270°）、5%以内0/1801候補。10%へ緩和すると許容内候補あり。python test_browser.py: Chromium set_contentでデモ、条件変更、PWM、異常入力、JSON実保存、リセット、390px幅を確認。JS例外・外部HTTP要求0件。file URL直接起動と他ブラウザは未検証。

## 重複確認
専用ブランチ431ディレクトリ名と関連README8件を確認。音声モノラル案は既存MonoMarginと重複したため棄却。FocusPatch、PanoMargin、露光しらべ、LED配線などとは異なる撮影中の複数光源時間積分を対象。全既存ソースの照合は未実施。
