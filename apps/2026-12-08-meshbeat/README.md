# MeshBeat / 網点干渉ラボ
2026-12-08 · MVP · 日本語中心 / English labels

## 対象・選定理由
小規模スクリーン印刷工房、Tシャツ作家、製版学習者。試し刷り前に角度候補を絞る。
国内：GOCCOPRO Forum は線数・角度によるモアレの実例を示す。アサダメッシュはバイアス角度の調整を解説。
海外：Halftoned はメッシュ数からLPI・角度を提案。Zorofilm はメッシュとLPIの比率を計算する。
差別化仮説：横縦メッシュ数、網点高調波、角度誤差を明示した比較で、一般的な比率計算を補完する。検索流入と工房内共有を想定。売上・利用者数・支払意思は未検証。
- https://goccoproforum.net/jp/lpi-angle/
- https://asadamesh-global.com/jp/product-introduction/screen_printing_basics/
- https://halftoned.app/learn/halftone-lpi-calculator
- https://zorofilm.com/ja/tools/mesh-lpi-calculator

## 起動・操作
index.html をブラウザで開く。依存ライブラリ・API・登録不要。数値入力→計算→上位角度を適用→JSON保存。入力変更時は旧結果を消去。外部通信・永続保存なし。

## モデル
メッシュ基本波 M=(mx,0),(0,my) [cycles/in] と網点の回転整数高調波 H=LPI·R(angle)(h,k) の差のノルムを評価。指定次数の正方形範囲で全列挙。誤差区間で角差の絶対値を最小化し、解析的に最小差周波数を求める。周期=25.4/f [mm]。完全一致はDCであり縞ではないが、角度誤差内の一致は長周期が任意に現れ得るため、別扱い（数値閾値1e-8 cycles/in）。180角度の候補を最悪差周波数の降順で比較。最適化は刻み内のみ。同点付近は浮動小数点誤差で順序が変わり得る。模式図は単一正弦波・有限画素のためエイリアシングもあり得る。強度、糸径、張力、インク、メッシュ高調波、多色版、実機品質は未評価。物理的なモアレ発生・視認性を保証しない。
初期例：200/190 TPI、50 LPI、±1°、次数4。0°は一致点、上位67.5°（22.5°と対称）は最悪差周波数約26.177 cycles/in、周期上界約0.970 mm。

## テスト
- `node test.cjs`：200乱数ケース（直交座標の参照計算、各201角度の標本による誤差下界検証、90°対称性）、固定9検査、全合格。角度標本は連続最適化の独立厳密証明ではない。
- `python test_browser.py`：Chromiumで同一HTMLの直接読み込み、初期結果・候補適用・JSONダウンロード・不正値・初期化・390px幅を検査、合格。JS例外0、外部HTTP要求0。file URLは管理制限で拒否されたため直接読み込みで代替。他ブラウザ・実機未検証。
- 重複確認：会話内先行案とGitHubコミット検索7語（sieve, screen printing, halftone, moiré, risograph, stencil, overprint）。検索結果0件。全apps一覧・全ソースは未確認。
