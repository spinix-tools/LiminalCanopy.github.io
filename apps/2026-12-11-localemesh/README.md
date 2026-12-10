# LocaleMesh — 多言語公開計画の差分監査
2026-12-11 / MVP。index.html をブラウザで開く。依存ライブラリ、登録、外部通信なし。

## 対象と選定理由
多言語サイトの制作会社、越境EC担当者、翻訳・SEO・QA担当者。経産省の2025-08-26発表では2024年の中国消費者による日本事業者からの越境EC購入額は2兆6372億円（前年比8.5%増）。アプリ需要の間接指標であり市場規模ではない。国内の公開前監査チェックリストも確認した。
- [経産省](https://www.meti.go.jp/press/2025/08/20250826005/20250826005.html) / [国内監査事例](https://rebranding.co.jp/media/hreflang-audit/) / [Google公式仕様](https://developers.google.com/search/docs/specialty/international/localized-versions?hl=ja)
- [Screaming Frog](https://www.screamingfrog.co.uk/seo-spider/tutorials/how-to-audit-hreflang/) はクロールと相互参照監査、[Merkle](https://technicalseo.com/tools/pages/home.php) はタグ検証、[InBrowser](https://inbrowser.app/ja/tools/hreflang-checker/) と [Microdeck](https://microdeck.tools/ja/tools/hreflang-checker/) はローカル解析も提供。
- 差別化仮説：既存のタグ生成・検証と競わず、独立した期待対応表と採録記録の差を、追加・削除・重複・未確認として出力する。整合しているが別商品の翻訳先に向くタグも計画との不一致として検出する。公開前QAでの反復利用を狙う。市場規模・支払意思・競合全機能・独占性は未検証。
- 重複確認：直近の会話の成果物とGitHub関連コミット検索を確認。検索は既知のCueRemapも返さず、専用ブランチ全一覧取得も失敗したため全既存作品との比較は未実施。

## 操作と仕様
期待表：グループ、言語、URL。実装記録：参照元URL、言語、参照先URL。タブ区切り。確認済みのタグなしページはURLのみ1行、未確認ページは入力しない。期待表1000行・グループ30言語・記録20000行まで。完全クラスタを期待し、同一グループ内のx-defaultなどのURL共有可。異なるグループ間のURL共有は不可。言語は小文字化し構文のみ検査。URLは前後空白を除き文字列一致、正規化・HTTP状態・canonical・内容同等性・実際のタグ採録は対象外。記録は完全採録前提。範囲外ページには削除提案しない。タグ生成・絞り込み・JSON保存。架空例は4ページ中3確認、追加3、削除2、重複1、未確認1。Googleは部分的な相互リンクも処理しうるため、本ツールの計画差分は検索エンジンのエラー判定ではない。秘密情報・個人情報を含むURLは入力しない。

## テスト（実行済み）
- node test.cjs：独立リスト参照400ケース、不正入力8件、固定ケース、1000ページ境界、HTMLエスケープ合格。
- python test_browser.py：システムChromiumでHTML直接読込、絞り込み、タグ選択、JSON実ダウンロード、変更時無効化、不正入力、初期化、390px幅、JS例外・外部HTTP要求0件。file URLは管理ポリシーで拒否され直接読込で代替。他ブラウザ・実サイト未検証。
- テストのみNode.js、Python PlaywrightとChromiumを使用。追加API課金・個人情報収集なし。
