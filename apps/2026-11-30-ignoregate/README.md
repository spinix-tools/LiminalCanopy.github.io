# IgnoreGate — .gitignore change audit

2026-11-30 / MVP / 日本語・英語併記UI / 依存なし

## 対象と選定理由
開発者・Web制作会社・OSS保守者が、ルート .gitignore の改訂前後で未追跡パスの除外状態を監査する。国内の実務解説に親ディレクトリ除外・否定規則の失敗例があり、海外にも専用テスターがある。市場規模・検索量・支払意思は未測定。
- 日本: https://git-scm.com/docs/gitignore/ja ; https://qiita.com/daisuke-nagata/items/f598279a9fd433664b11
- 海外: https://git-scm.com/docs/gitignore ; https://ignoredebugger.com/ ; https://bugstobuild.com/tools/gitignore-tester ; https://marvins.tools/glob-tester
- 差別化仮説: 単一ルール集合の診断は既存サービスも提供。2版を同じパス集合で比較し、新規非除外・新規除外・状態不変だが根拠変更を分け、親ディレクトリの遮断理由を表示する変更レビューに特化。独占的機能とは未確認。
- 既存334アプリのディレクトリ名と gitignore / ignore rules / git ignore のコミット検索で直接の重複は見つからず（検索は全実装の完全検査ではない）。

## 使い方
index.html をブラウザで開く。サンプルの前後ルールと匿名化パスを編集し「変更を監査」。差分フィルタ、前後交換、JSON保存が可能。初期例7件: 新規非除外2、新規除外1、状態不変4（根拠差1）。同一パスは集約。JSONには入力ルールとパスが含まれるため共有時に注意。

## 検証
- `node test.cjs` : Git 2.47.3 の check-ignore --no-index と5,307パス判定を照合、固定11アサーションも合格。ディレクトリは実体を作り末尾スラッシュなしでGitに問い合わせた。生成テストは全パターンの完全証明ではない。
- `python test_browser.py` : Chromiumでサンプル・フィルタ・交換・JSON実ダウンロード・無効化・未対応入力拒否・HTML非実行・390px表示を確認。ページ例外・外部HTTP要求0件。環境制限でHTMLをインライン読み込み。Python Playwright + Chromiumが必要。

## 範囲・制約
大文字小文字を区別するASCIIのルート規則のみ、最大各100ルール・500パス・20階層。* ? ** ! / とコメント、末尾スペース除去に対応。文字クラス、バックスラッシュ、複合連続アスタリスク、非ASCIIは拒否する。入れ子の.gitignore、グローバル除外、index、symlink、実ファイルの走査は扱わない。根拠差はルール文字列と遮断親の差（単なる行番号移動を除く）。非除外は実際のコミットや秘密漏洩を意味しない。外部通信、課金、登録、永続保存なし。秘密情報は入力しないこと。実リポジトリの確認はGitで行う。
