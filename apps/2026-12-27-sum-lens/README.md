# Sum Lens / 小数合計の誤差分解
2026-12-27 · MVP v1.0. `index.html` をブラウザで開くだけ。依存ライブラリ・登録・外部通信・追加API・永続保存なし。

## 対象・選定理由・差別化仮説
表計算の集計検証担当、データエンジニア、プログラミング教育。日本語のMicrosoft公式資料は浮動小数点演算による誤差を解説し、ヘルプの森は負の小数を含む集計の問い合わせ例を掲載。海外のPython公式資料も10進厳密計算と浮動小数点の差を扱う。競合のFloating-Point Summationは数値列の加算誤差を学べる。差別化仮説は入力文字列からbinary64への変換誤差と、その後の順次加算誤差を厳密に分離し、4順序・許容誤差・行別の変換誤差を一体で監査できること。需要の間接証拠であり、利用者数・支払意思・競合全機能は未検証。
- https://learn.microsoft.com/ja-jp/office/troubleshoot/excel/floating-point-arithmetic-inaccurate-result
- https://www.helpforest.com/excel/fx_formula/ex060014.html
- https://docs.python.org/3/tutorial/floatingpoint.html
- https://eakondratiev.github.io/floating-point-summation.htm

## 操作と範囲
1行1数値（整数18桁・小数12桁、最大10,000件）、許容絶対誤差を入力して解析。空行無視、指数・桁区切り不可。入力順、逆順、絶対値昇順・降順（同値は入力順）の順次加算。DataViewでbinary64の符号・仮数・指数を取得し、10^100スケールのBigIntで厳密に比較。非ゼロ入力の絶対値は1e-12以上で、binary64入力は2^-92の整数倍。その順次加算結果もこの格子上にあり、10^100の整数スケールに収まる。JSON保存・印刷。画面の短縮表示はNumberの文字列表現で、JSONには厳密値も収録。全順列の最適化・Excel等のSUM実装再現・測定誤差や会計規則の判定ではない。架空または非個人の数値のみ使用すること。JSONには変換誤差のある行の入力値が含まれる。

## 検証・重複
`python test.py`（Python、Node.js、Playwright、/usr/bin/chromium）：258データセット・4順序計1032結果を独立Fraction参照計算と照合、最大10,000件、不正7件、ChromiumのHTML直接読込・JSON実ダウンロード・許容誤差・変更時無効化・不正入力・リセット・390px幅、JS例外/HTTP要求なし。file URL、他ブラウザ、実際のExcelとの比較は未検証。サンプル厳密合計1.3、4順序の短縮合計0.30000000000000004/0/2/1.3。専用ブランチの791項目名と関連READMEを確認。SumTraceは珠算途中経過、DenomLensは割合分母、FormatFrontierは条件付き書式。CSVキー監査案はKeyFrontier等との重複で不採用。全ソース網羅比較なし。
