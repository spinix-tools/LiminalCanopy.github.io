# Crossfold — モノ合算の交差項監査
2026-12-30 / MVP 1.0. index.htmlをブラウザで開く。外部通信・登録・依存・追加APIなし。

対象: DTM制作者、ミックス担当、音響教育者。国内ではMonoCheckの紹介やWaves Japanの位相問題解説、海外ではVoxengo Correlometer（公式表示: 過去1年36,444ダウンロード）とKERN CHECKが帯域別診断を提供。需要の間接証拠であり本アプリの需要・収益性は未確認。差別化仮説は、各ステム内部のモノ損失とステム間の負の交差項を分離し、合計エネルギーを再構成してペア試聴できること。競合の全機能・独自性は未確認。
- https://projectofnapskint.com/monocheck/
- https://wavesjapan.jp/articles/tips-for-fixing-phase-problems-in-your-mix/
- https://www.voxengo.com/product/correlometer/
- https://www.kvraudio.com/news/kern-audio-releases-check---free-spectral-mono-compatibility-analyzer-plugin-vst3-and-au-66372/

操作: 合成デモまたは自作・解析許諾済みのPCM16 WAV 2〜6本（1/2ch、8–48kHz、30秒以内、合計36MiB以下、同じ開始時刻・長さ・レート）。モノは左右同一として扱う。ステレオエネルギー=(||L||²+||R||²)/2、モノ=||(L+R)/2||²。線形合算の二乗和を単独項とペア交差項に分解し、単独ステレオの総和を100として表示。負の交差項は相殺方向であり、聴感・物理的原因の確定ではない。試聴は全モード共通の0.2/素材数倍。CSV出力。合成例: 単独モノの和33.56、モノ交差項の和−33.56、合計モノ0、ステレオ100。

検証: node test.cjs 2410アサーション合格（150生成ケースの直接合算、ペア照合、固定・異常・WAV）。python test_browser.py ChromiumのHTML直接注入でデモ、試聴開始・停止・自然終了、CSV実ダウンロード、合成PCM16 WAV入力、権利チェック解除、リセット、390px幅、HTTP通信・JS例外なし。実聴、他ブラウザ、file URL、実案件、最大負荷は未検証。自動整列、周波数別、LUFS、マスターバス処理、非線形処理は対象外。

重複: 専用ブランチのapps一覧と関連README6件を確認。Mono DeltaはA/B区間差、Stem Witnessは基準とのヌル差、StemCheckは同期ループ、Comb Compassは遅延設計、MonoMarginは左右配合。今回はステム間の交差項分解。全ソース網羅比較ではない。
