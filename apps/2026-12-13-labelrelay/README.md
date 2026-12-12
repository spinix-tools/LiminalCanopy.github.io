# LabelRelay — 多言語展示ラベル監査
2026-12-13 / v1.0

**対象:** 小規模美術館・博物館、ギャラリー、展示制作者、学芸員課程。日本語・英語の展示原稿を削らず、指定文字サイズとラベル寸法で配置を比較する。

**選定理由・差別化仮説:** 国内では地域創造が壁面に掲示できる言語数の制約を指摘。海外では Australian Museum が展示ラベルの文字サイズ・行長などに配慮を促す。既存の展示の台帳、ArtPlacer、ArtFlow Pro はラベル生成・印刷を中心とする。LabelRelay は上下・左右・別々の2枚で必要高さを比較し、文字サイズを自動縮小しない設計監査に特化する。市場規模・支払意思・競合全機能は未検証。

## 使い方
`index.html` をブラウザで開き、両言語の原稿、幅・高さ・余白・間隔・文字サイズ・行送りを入力。3方式の必要高さと不足量を確認し、方式を選択してプレビュー。JSON保存、収まる方式の印刷操作が可能。外部依存なし、入力の外部送信・自動保存なし。

## 調査資料（2026-12-13確認）
- 地域創造: https://www.jafra.or.jp/library/letter/backnumber/2017/269/4/1.html
- Australian Museum: https://australian.museum/learn/teachers/learning/writing-text-and-labels/
- 展示の台帳: https://booth.pm/ja/items/8927357
- ArtPlacer: https://help.artplacer.com/support/solutions/articles/65000189243
- ArtFlow Pro: https://www.artflow-pro.com/tools/wall-label-maker

## テスト
`python test_browser.py`（Playwright、システムChromium）。ファイルURLは管理制限で拒否されたためHTML直接読み込みで実施。初期サンプル（160×85mm、18pt）: 上下98.2mm、左右101.7mm、別々58.9mm（各枚の最大）。別々のみ収まる。選択、JSON実ダウンロード照合、印刷ボタン制御、4条件の高さ不変性、3方式のDOM寸法照合、不正入力、HTML非実行、各3000文字、390px幅検査に合格。JS例外・HTTP要求0件。

## 制限
CSS 96dpi換算と端末の利用可能フォントに依存。必要高さは0.1mm単位で切り上げ。左右等幅、横書き、本文同一サイズ、別々方式は同一寸法の板2枚。文字数上限はUTF-16コード単位。翻訳同等性、視認距離、禁則の完全性、実物印刷、他ブラウザ、当事者評価は未検証。実測寸法・実際のフォントで試し刷りが必要。GitHubの既存apps一覧取得は失敗、関連5語のコミット検索は0件。全既存ソースの照合は未実施。
