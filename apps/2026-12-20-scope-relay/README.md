# ScopeRelay / 仕様の交換案
2026-12-20 · MVP · `index.html` をブラウザで開く。登録・外部依存なし。

## 対象・市場・差別化仮説
固定額で受注するWeb制作者・デザイナー・小規模開発チーム。国内では厚労省が仕様変更の合意・費用見積を推奨し、フリーランス法特設サイトは不当な変更・やり直しを取り上げる。海外ではUpwork（2025-04-07）が追加作業による収益低下を説明し、PMIは固定額・固定期間での機能交換を紹介する。国内ScopeNoteと海外ScopeYesは追加料金の算出・変更管理を提供する。本作は追加請求案だけでなく、工数と外部費用の両方を満たす延期候補を損失点順に列挙する交渉前の比較ツール。機能交換自体は既知であり、世界初・需要規模・支払意思・競合の全機能は未確認。
- 国内需要: https://www.mhlw.go.jp/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/it/point7.html / https://www.jftc.go.jp/freelancelaw_2024/index.html
- 国内競合: https://booth.pm/ja/items/8875339
- 海外需要: https://www.upwork.com/resources/how-to-avoid-scope-creep / https://www.pmi.org/learning/library/agile-problems-challenges-failures-5869
- 海外競合: https://www.scopeyes.com/ / https://github.com/rene-kropf/scopeguard

## 操作・モデル
追加工数・外部費用・現行の余裕・延期可能な作業（最大16件）を入力。最大65,535通りの非空部分集合から両制約を満たす上位3案を探索。損失点、件数、回避工数、回避費用、入力順由来のマスク順。必須は除外しない。現行維持時の余裕超過分の参考追加見積と、編集可能な相談文・TXT・印刷。サンプルでは6時間・1万円の不足を、事例ページとアニメーションの延期（7時間・1万円、3点）で補う。現行維持の参考追加見積は46,000円。既発生費用・依存関係・納期・税・利益・契約は自動判断しない。延期は双方の合意が前提。通貨は整数単位、工数は15分単位。入力はページ内のみ、保存・送信・追跡なし。

## 検証
Node構文確認、Chromium（HTML直接挿入）でサンプル・案選択・編集・TXT実ダウンロード・入力変更時の旧結果無効化・不正刻み・必須保護・余裕内・重複名・390px幅を確認。独立Python全列挙250ケース一致、JS例外・外部HTTP要求0件。管理環境でfile URLが遮断されたため直接起動は未検証。他ブラウザ・実案件・印刷結果は未検証。専用ブランチ733件のディレクトリ名と関連4 READMEを照合。全ソース比較は未実施。
