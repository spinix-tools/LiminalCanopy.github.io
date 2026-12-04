# TurnMargin — 譜めくり余裕監査
2026-12-04 / v1.0

**対象:** 吹奏楽・室内楽のパート譜作成者、楽譜浄書者、演奏者。国内では MuseScore 日本語資料に段・改ページの手動制御があり、LilyPond 日本語資料でも休符に基づく改ページを扱う。海外では LilyPond の自動改ページと forScore の半ページ表示・自動送りが既に存在する。需要の存在を示す機能例であり、販売数・検索量は未調査。

**仮説:** 楽譜制作ソフトを問わず、通常・速い演奏の2条件で秒単位の譜めくり不足を比較し、固定段高さとページ上限のもとで改ページを提案する補助ツール。自動改ページ自体は既存技術であり、新規性は条件比較・可視化・導入不要の組合せに限定する。

**起動:** index.html をブラウザで開く。見出しなしCSV（段ID,高さ単位,通常休止秒,速い休止秒）を貼り、上限と必要秒数を指定して計算。最大120段、60ページ。JSONには秒数を整数ミリ秒で保存。DPは不足境界数、2条件の不足時間合計、ページ数を辞書順で最小化する。見開きは第1ページが右側、奇数ページ後だけめくる。最終ページ後は対象外。高さ優先の先詰めを比較対象とする。

**テスト:** `node test.cjs` — 独立全探索800条件（実行可能・不能）、固定サンプル、不正入力6件、120段合格。`python test_browser.py` — Chromium同一HTML直接読込、JSON保存、入力変更時の無効化、見開き、不成立、文字列非実行、390px幅、外部HTTP・JS例外0件。file URLは環境管理制限で拒否。サンプルでは3ページ、2不足境界→0、不足5秒→0。

**制限:** 休止時間は利用者が演奏・読み取り条件を含めて指定する。段の再組版、反復、テンポ自動推定、楽譜ファイル解析、実演、他ブラウザ、市場規模・収益性は未検証。ネット送信・API・外部ライブラリなし。重複調査は会話内作品とリポジトリのコミット検索（page turn, pageturn, 譜めくり, score page, TurnMargin）で直接一致なし。apps一覧取得は非対応で全件照合未実施。

**参考:**
- https://musescore.org/ja/print/book/export/html/329734
- https://lilypond.org/doc/v2.25/Documentation/notation/optimal-page-turning.ja.html
- https://lilypond.org/doc/v2.27/Documentation/notation/page-breaking
- https://www.forscoreapp.com/kb/
- https://forscore.co/kb/autoturn/
