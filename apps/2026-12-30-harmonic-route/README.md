# Harmonic Route — 弦の倍音運指計画
2026-12-30 / MVP 1.0。index.html をブラウザで開く。外部依存・登録・通信なし。

## 対象・選定理由・差別化仮説
弦楽器の作編曲者、現代音楽の奏者、楽器法の学習者。国内のOTO×NOMAは自然・人工ハーモニクスの楽器法を解説（https://kensukeinage.com/orchestration_strings_technic01/）、日本語版Flatは両奏法の記譜を提供（https://help.flat.io/ja/music-notation-software/harmonic/）。海外ではLigeti QuartetのString harmonics calculatorが単音から候補を探し（https://harmonics.ligetiquartet.com/）、Dorico Proは人工倍音の記譜と実音計算を提供（https://www.steinberg.help/r/dorico-pro/6.2/en/dorico/topics/notation_reference/notation_reference_harmonics/notation_reference_notes_harmonics_c.html）。2026-12-30確認。単音候補の列挙に対し、連続する実音列で到達可能性と最小費用経路を求める点を差別化仮説とする。需要規模、収益性、競合の全機能は未検証。専用ブランチの876項目名と関連READMEを比較し、ペダル・曲間音量案は重複のため見送った。

## 操作・計算モデル
MIDI番号列1〜80音、楽器、弦長、許容セント差、押弦上限、指間距離、隣接音間の移動上限、弦変更費用を指定。自然倍音は第2〜6倍音のナット側最初の節（座標L/n）、人工倍音は第4倍音のみ（押弦音=目標−24半音、開放弦より高い位置、触弦は残り弦長の1/4）。自然倍音は実音の理論周波数と平均律の差が指定内の候補のみ。人工は平均律押弦の理想モデル。基準位置は自然=触弦、人工=押弦。初音位置は自由、縦移動距離+弦変更回数×指定費用を動的計画法で最小化。到達不能なら最長接頭部の経路と最初の失敗位置を表示。候補全件、到達状況、経路グラフ、JSON出力。初期架空例は9/9音、286.799 mm、弦変更0回。弦長初期値は説明用概数。個々の手の形、横移動、他の節、弓、音価・テンポ、発音の難易度、実楽器の調弦・非理想性は評価しない。音源取得・録音・個人情報収集・APIなし。

## テスト
`node test.cjs` 309件合格（固定8、300生成条件の候補経路全列挙との比較、最大80音1）。初回は失敗位置のテストデータが第1音から候補なしだったため、両音に候補がある入力に修正。`python browser-test.py` Chromiumで初期化、390px幅、入力変更、到達不能、不正入力、楽器切替、リセット、JSON実ダウンロードと値の照合、ページ例外・外部HTTP通信なしを確認（HTML注入方式）。実演奏、他ブラウザ、利用者評価は未検証。
