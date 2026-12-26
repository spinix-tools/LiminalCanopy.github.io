# Page Triad — 紙・本文・ページリスト照合
2026-12-27 / MVP v1.0

## 対象・選定理由
電子書籍制作、教材点訳・アクセシブル出版担当者。紙の教材と電子版で同じページを開くため、本文のページマーカーとページリストの対応が重要。国内の日本ライトハウスは2025年3月31日にEPUBアクセシブル化マニュアルを公開。海外のDAISYは紙・電子混在授業でのページ移動の便益を説明。市場規模・支払意思は未測定。
- https://www.lighthouse.or.jp/iccb/informations/informations-503539/
- https://www.atdo.jp/17
- https://kb.daisy.org/publishing/docs/navigation/pagenav.html
- https://kb.daisy.org/publishing/ja/navigation/pagelist.html

## 競合・差別化仮説
EPUBCheck (https://w3c.github.io/epubcheck/) は規格・内部参照の検証、Ace by DAISY (https://daisy.org/activities/software/ace/) はアクセシビリティ監査、epubcheck-standalone はブラウザ内規格検証。本作は人手で確定した原本ページ順を第三の入力にして、存在する別ページへの誤リンク、欠落、重複、逆転を照合する。競合に同等機能がないとは断定しない。日本語・英語の検索流入を起点に、編集者がTSVを容易に用意できるか検証する。
重複確認: hourly-app-lab/apps の790項目の名称と関連5 README冒頭を確認。FolioRelay/FolioShift は索引の改版移植、AnchorLedger はサイト改修前後のリンク監査。全コード比較は未実施。

## 起動・仕様
index.htmlをブラウザで開く。原本の収録対象ラベルを1行ずつ、本文マーカーとページリストをラベルと共通基準のファイル#IDのTSVで入力。本文とリストはそれぞれ実際の順序。照合、要確認フィルター、JSON保存、印刷。各2,000行、各項目300文字。原本ラベルは一意。順序警告は先行する既知ラベルより原本順位が小さい行を示す。サンプルでは3件一致、3件要確認（2件別ページ、1件リスト欠落）。
URLの正規化・相対解決、EPUB直接抽出、原本内容照合、規格準拠、同じページラベルの複数系列は対象外。本文マーカーが正しいという仮定でリンクを照合する。原本と本文の対応自体は人手確認が必要。入力はメモリ内のみ。外部通信・有料API・個人情報収集なし。

## テスト
python test_browser.py（Python Playwright + /usr/bin/chromium）。HTML直接挿入で独立Python参照計算300/300、2,000行境界、形式不正・行数超過・原本重複の拒否、サンプル、フィルター、JSON実ダウンロード、入力変更時の無効化、リセット、文字列の非HTML実行、390px横溢れなし、ページ例外・外部HTTP要求0件を確認。実EPUB、file://起動、他ブラウザ、支援技術、印刷結果、実需・収益性は未検証。
