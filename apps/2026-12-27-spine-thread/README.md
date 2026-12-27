# Spine Thread — EPUB目次の読書順監査 / 2026-12-27

## 対象・選定理由
同人電子書籍、個人出版、電子書籍制作・アクセシビリティQA。国内では電書魂がEPUBCheckの目次とspineの順序不一致を具体的に報告。DAISY日本語ナレッジベースも文書への目次リンクを推奨。海外ではJutohのFAQが同じ警告と修正方法を解説し、Sigil・EPUBCheck・JforF Tools等が編集や検証を提供。需要の定性的な証拠であり市場規模・支払意思は未検証。
- 国内 https://densyodamasii.com/?p=3726
- 国内 https://kb.daisy.org/publishing/ja/navigation/toc.html
- 海外 https://www.jutoh.com/kb/html/section-0404.html
- 海外 https://tools.jforf.pro/en/tools/epub-package-reference-check/

## 差別化仮説・操作
index.htmlを開き、展開済みEPUBのOPFパス・OPF XML・nav XHTMLを貼り付けて照合。目次リンクのファイル単位のspine位置を表示し、最長非減少部分列を動的計画法で求める。解決済みリンクだけを平坦な列として扱った場合の最少移動件数と候補の一例、主読書文書の未参照、spine外・非対応リンクを表示しJSON保存する。単なる警告の列挙でなく修正の優先箇所を示す点が差別化仮説。EPUBCheckの代替ではない。入力は端末内、外部依存・通信・登録・永続保存なし。

## 検証・制約
python test_browser.py（Playwright・Chromium）で200件の独立全列挙照合、初期例、相対パス、外部リンク、spine外、非linear、DTD拒否、JSONダウンロード、入力変更、XMLエラー、初期化、390px幅、JS例外・HTTP(S)要求なしを確認。HTML直接挿入方式。最大各100万文字、spineとTOC各1000件。EPUB 3の限定的なXML解析でありスキーマ検証、ZIP直接読込、実ファイル・フラグメントの存在、同一ファイル内順序、目次階層を保つ修正、読書システム互換性は未検証または対象外。外部URL、query、base/xml:base、外部DTD非対応。未参照は必ずしも違反でなく、同点解の候補は一意ではない。架空のサンプルは構造の説明用で完全なEPUBではない。

重複確認: 専用ブランチappsの809項目の名称、関連README 5件の冒頭を確認。ChapterRelay（音声章時刻）、AnchorLedger（静的サイトリンク改修）、OrderWitness（文字列照合）、Orichapter（折丁）、Order Repair（実験順序）とは対象・機能が異なる。全ソース比較・競合全機能比較は未実施。
