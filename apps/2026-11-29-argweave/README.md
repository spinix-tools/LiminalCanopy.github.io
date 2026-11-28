# ArgWeave / 引数の織り直し
2026-11-29 · MVP v1.0

## 対象・選定理由
翻訳者、ゲーム・組込み・デスクトップアプリのローカライズ担当、C系ソフトウェアのQA。日本語と英語などの語順差により、printfの消費引数の順序を誤る問題がある。国内向けLocaleQAはプレースホルダー検査を提供、日本語訳gettext資料も位置指定と型検査を解説。海外のGNU gettextのmsgfmtは型・個数・位置指定を検査し、Lintlは変数名比較、LQA Checkerは記号の個数比較を提供。課題の間接証拠であり、検索量・市場規模・支払意思は未検証。

## 差別化仮説
単なる記号の一致判定でなく、値・動的幅・動的精度の消費順と型を引数番号ごとに表示し、翻訳者が指定した対応順から位置指定形式を生成して再監査する。msgfmtの代替ではなく、その前段での修正支援。競合に同等機能がないとは断定しない。既存303件のapps名、コミット検索4語、LocalePath等のREADMEを確認。LocalePathは辞書のフォールバック比較であり直接の重複なし。全ソースの網羅照合は未実施。

参照（2026-11-29）:
- https://localeqa.com/ja
- https://ayatakesi.github.io/gettext/0.19.8.1/html/c_002dformat-Flag.html
- https://www.gnu.org/software/gettext/manual/gettext.html
- https://lintl.io/en/tools/placeholder-variable-mismatch-checker/
- https://github.com/zirafinjezik/lqa_checker

## 操作・制限
index.htmlを開く。原文・翻訳案を入力すると引数番号別の役割と型の差を表示。翻訳案の消費スロットに対応する原文番号を入力し、候補を生成・適用できる。JSON出力あり。各4000文字・100消費スロット、%s/%d/%f・数値幅/精度・動的幅/精度・位置指定・%%限定。フラグ、長さ修飾子、その他の変換、実行、PO一括処理は対象外。契約は型・役割・使用回数の一致を指す独自の厳格な検査であり、実際のC/POSIX規格適合や翻訳の意味を保証しない。同型引数の意味交換は自動検出不能。%%の個数差は別途注意表示。実環境とmsgfmt等で最終確認。外部API・依存ライブラリ・通信・永続保存なし。秘密情報や個人情報は入力しないこと。

## 検証
node test.cjs: 固定16件・生成400件合格。python test_browser.py: Chromiumで初期値、候補生成・適用、JSONダウンロード、不正入力、旧候補無効化、入力の非実行、390px表示に合格。JS例外・HTTP(S)要求0。ブラウザは同一HTMLのset_contentで検査。初期サンプルの引数契約差異3件→0件。実際のCランタイム、他ブラウザ、翻訳品質、収益性は未検証。
