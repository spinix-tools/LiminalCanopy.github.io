# Mono Delta — モノ互換性の差分監査

2026-12-29 / MVP v1.0

- 対象: DTM制作者、ミックス／マスタリング担当、修正前後を検証する音楽制作チーム。
- 選定理由: 日本のMonoCheck紹介（https://projectofnapskint.com/monocheck/、2026-10-30）に加え、海外のVoxengo Correlometer（https://www.voxengo.com/product/correlometer/）はメーカー表示で過去1年36,444ダウンロード。位相診断の需要を示す間接証拠。独自製品の需要や売上は未検証。
- 差別化仮説: TPX Phase Problem Detector（https://github.com/kaygusuzemre/tpx-phase-problem-detector）やSoundLucid（https://www.soundlucid.com/audio-analysis/phase/）はローカル解析・時系列等を提供する。Mono Deltaは同じ開始時刻のA/B書き出し間のモノ損失差に焦点を絞り、悪化区間を特定・選択して4方式で試聴し、CSVに残す。競合の全機能・独自性は未監査。
- 使用: index.htmlをブラウザで開き、合成デモまたは解析権利のあるステレオ音源2件を選択（各50 MiB以下、180秒以内、ブラウザでデコード可能な形式）。共通時間の窓ごとに計算。悪化閾値・無音除外閾値を調整可能。音量は試聴時0.25倍。送信、外部ライブラリ、API、録音、既存楽曲は不要。
- 数式: 損失 = -10 log10(E[((L+R)/2)^2]/E[(L^2+R^2)/2])。完全相殺は100 dB上限、無音または閾値未満は比較除外。差 = B損失 - A損失。自動時間合わせ、周波数別測定、聴感ラウドネス、原因特定、DAW連携なし。悪化は品質の断定ではない。
- 検証: `node test.cjs` 209/209合格（独立の交差項式、ゲイン不変性、境界条件等）。`python browser_test.py` Chromium合格（HTML直接注入、合成デモ、選択、再生開始停止、CSV、390px、合成WAVデコード、権利チェック解除、外部HTTP・JS例外なし）。実聴・他ブラウザ・実案件未検証。合成例: 16窓、2秒悪化、最大+6.49 dB。
- 重複: 直近のCue Stitch、Pulse Locksmith、Stick Relay、Pedal Cartographer、Key Truce、Tail Ledgerとは異なる。全リポジトリ一覧の取得に失敗し、完全監査は未完了。
