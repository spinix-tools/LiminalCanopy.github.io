# StitchStop Audit / 刺繍の色順検算
2026-12-21 · MVP 1.0。index.html をブラウザで開く。依存ライブラリ・登録・外部通信・追加課金なし。

## 対象・選定理由・差別化仮説
刺繍ミシンの工房、図案制作者、教室。日本語圏のEmbrizoは色順・作業指示書を提供し、ブラザーは糸替えを減らす色順ソート（重なりには制約あり）を提供。海外のWilcom、Embird、Embrillianceにも色順最適化があり、Embrillianceはアップリケなどの必須停止の保持を説明する。競合が多いので、機械ファイル編集ではなく、利用者が明示した先行制約と必須停止について独立した検算・最少値・同色再登場の証拠経路を提示する点を差別化仮説とする。市場規模・検索量・支払意思は未検証。
- https://www.embrizo.com/ja/tools/embroidery-run-sheet
- https://support.brother.com/g/s/hf/htmldoc/hsm/om/888p6x/en/07_03_05.html
- https://docs.wilcom.com/embroiderystudio/28/en/ProductHelp/Modifying/combine/combine-16.htm
- https://www.embird.net/sw/embird/tutorial/clrsort/clrsort.htm
- https://www.embrilliance.com/Help/Platform%20Mac%201176/keepcolorstop1.htm

## 操作・モデル
最大14ブロックのID、糸コード、先行ID、必須手作業停止(0/1)と比較順序を入力。部分集合と直前色を状態にしたDPで、制約を満たす全順序の最少色替え数（初回装着を除外）を計算。必須手作業停止は色替えと別に集計し、各ブロックに付随する。異色を経由する同色間の有向経路を色別に一例提示。経路がないことは全色の一群化を保証しない。循環、順序違反、不正入力を検出。JSON保存・印刷。サンプルは色替え5→3、必須停止2、redの証拠A→B→C。

## テスト・限界
node test.cjs：独立順列全探索300ケース、最適順序と証拠経路の検証、サンプル、順序違反、循環、入力拒否7件、14ブロック境界、全合格。python test_browser.py：Chromium + Playwright、HTML挿入、JSON実保存、順序違反、循環、旧結果無効化、リセット、390px、HTML非実行、JS例外・HTTP要求0件、合格。直接ファイル起動、実印刷、他ブラウザ、実機縫製は未検証。入力した依存関係のみを扱い、重なりの自動検出、糸切り、張力、機種別停止、実時間、品質や安全性の保証はしない。

## 重複確認
専用ブランチの766項目名、関連10 READMEを照合。ITORELAYは作品横断の段取り、NeedleCacheは固定順での糸こま装着、StitchRouteは手刺し経路。今回は作品内の依存制約と必須停止の検算。全既存ソースの網羅比較は未実施。
