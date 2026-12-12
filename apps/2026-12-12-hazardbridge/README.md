# HazardBridge — 静的1ハザード検査 / Static-1 hazard audit

2026-12-12 | Open `index.html` in a modern browser; no build, backend, account, or network needed.

## 対象・市場 / Target & market
論理回路を学ぶ学生・教員、デジタル設計の初学者。三重大学のシラバスにはハザードと回避が明記され、法政大学の2026年度講義もカルノー図を扱う。海外の教材も静的1ハザードと冗長項の関係を説明する。K-Map Solver と Mantiq は既に最小化・回路図等を提供する。競合の全機能は未検証で、需要規模や支払意思は不明。
- https://syllabus.mie-u.ac.jp/?action=display&id=13291
- https://yamin.cis.k.hosei.ac.jp/lectures/logic/
- https://open-book-project.github.io/courses/csa_course/karnaugh-maps-and-minimisation.html
- https://k-mapsolver.online/en/about
- https://github.com/usamagulzar/mantiq

## 差別化仮説 / Hypothesis
既存SOPを残す最少追加案と、全体を組み直すハザード対策済み最少SOPを区別。各1→1遷移の共通項を表示し、通常の最少SOPと比較する。授業の演習・設計レビューで反復利用を狙う。既存apps 627件の名前と hazard / Karnaugh / Boolean minimization のコミット検索で明白な重複なし（全コード未比較）。

## 使い方 / Usage
2〜4変数、各項を `11-`（AB）や `0-1`（¬AC）の形式で入力。`-` は不問、空欄は定数0。検査、修復適用、JSON保存。例は `-11`（BC）を1項追加し、未被覆遷移を1→0件にする。
全3^n個の立方体からOFF集合に触れない主項を抽出。ON点・隣接ONペアを集合被覆として厳密探索。項数、次いでリテラル数を最小化。既存項は追加案で保持する（重複入力は集合化）。2段AND-OR、1ビット変化、確定真理値に限定。実際の遅延・多入力変化・動的ハザード・合成後回路の安全性は対象外。個人情報収集・外部送信なし。

## テスト / Tests
- `node test.cjs` — 2変数全16、3変数全256、4変数疑似乱数100の計372真理値表×3目的を独立部分集合列挙と照合。真理値・遷移被覆も検査。標準例、定数、異常入力5件合格。
- `python test_browser.py` — システムChromium + Playwright、HTML直接読み込み。修復、エラー、定数0、JSONダウンロード、390px幅、JS例外・外部HTTP要求0件。実回路・他ブラウザ・教育効果は未検証。
