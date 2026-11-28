# PairBudget / テスト予算ラボ
2026-11-29 · v1.0

## 対象・選定理由
小規模QAチーム、Web制作会社、個人開発者。リリース前の残り時間が少ない時に、既に設計された未実施テストからどれを選ぶかを支援する。国内では[AGESTの組み合わせテスト解説（2026-08-18）](https://agest.co.jp/column/2026-08-18/)や[GIHOZ](https://www.veriserve.co.jp/helloqualityworld/media/20240226001/)が制約・特定組合せを扱う。海外では[PictRider](https://github.com/takeyaqa/PictRider)が制約付き生成、[QA Vibes](https://qavibes.com/tools/pairwise-test-generator)が既存ケースの検査と追加生成に対応。[NISTの2024年の研究概要](https://www.nist.gov/publications/ensuring-reliability-through-combinatorial-coverage-measures)も組合せ網羅の計測意義を示す。市場規模・有料需要は未検証。

## 差別化仮説
新規テスト生成・網羅率計測そのものは既存機能。本作は実行済みのペアを除き、候補ごとの見積り時間と因子ペアの重要度を考慮し、残り時間内で新規の重み付きペア得点を厳密最大化する。得点同点なら時間、さらに件数を最小化。専用ブランチのapps一覧、関連4語のコミット検索、直近案、ReproAtlas・分岐灯等のREADMEを確認した範囲では直接の重複なし。全ソースの精査は未実施。

## 使い方
index.htmlをブラウザで開く。初期サンプルを参考にJSONのfactors（2〜6因子、各1〜4値）、exclude（禁止部分条件）、done（実行済み）、candidates（最大16件、costは分）、weights（因子ペア単位の重要度1〜20）を編集し、残り時間を入力して計算。成立可能なペアだけを分母にし、実行済み・追加予定・未網羅・成立不能を区別。JSON保存可能。外部API、登録、入力送信・永続保存なし。秘密情報や個人情報は入力しないこと。

## 検証
`node test.cjs`：固定8件、独立全列挙との200ケース照合に合格。`python test_browser.py`：Chromiumでサンプル、予算0、入力エラー、旧結果無効化、リセット、JSONダウンロード内容、390px幅、JS例外・外部HTTP要求0件を確認（環境制約により同一HTMLをset_contentで読み込み）。初期値12分で11分・3件を選択、実行済み3/11→見込み10/11ペア、重み付き5/19→18/19。残り1ペア。候補集合内での最適性であり、候補の生成、テスト成否、3因子以上、見積り誤差、他ブラウザ、実務での欠陥検出率は未検証。網羅率は品質保証ではない。
