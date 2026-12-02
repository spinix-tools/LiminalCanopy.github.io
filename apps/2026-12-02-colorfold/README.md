# ColorFold / カラー印刷予算設計
2026-12-02 · MVP 1.0

## 対象・選定理由
小規模ZINE、同人誌、学生団体、教材・公演パンフレットの制作者。中綴じのページ順を固定し、カラー必須ページを守りながら、予算内で希望カラーの重要度合計を最大化する。

国内需要の手掛かり： [冊子印刷工房](https://www.printsassi.com/nc41mixa4t) は混在印刷を論理ページ単位で見積もる。[法政大学](https://tedu.ws.hosei.ac.jp/print/) は色別印刷ポイントを設定。海外：[University of Liverpool](https://www.liverpool.ac.uk/it/printing/specialised-printing/print-costs/) は両面印刷の片面単価を区別、[UIC](https://help.uillinois.edu/TDClient/37/uic/KB/PrintArticle?ID=734) は用紙単位料金を掲載。料金体系の違いを示す事例であり、冊子の個別課金条件は要確認。
競合：[Imp](https://github.com/lukaszlasek/imposition-imp)、[ToolQuill](https://toolquill.net/printing/booklet-imposition-calculator)、[ImposeWorks](https://imposeworks.com/features/booklet-saddle) は面付け生成・ページ順計算を提供。差別化仮説は、面付けに連動したカラー予算の逆算と、必須・希望の優先度による選択。市場規模・利用意向・収益性・競合全機能は未検証。

## 起動・操作
index.html をブラウザで開く（依存なし）。表紙・白紙を含む4〜80ページを読書順に入力。0=モノクロ固定、R=カラー必須、1〜9=カラー希望の重要度。課金単位（論理ページ／片面／用紙）、カラー単位上限、綴じ方向、部数、単価を設定し最適化。緑はカラー維持、橙はモノクロ化候補。JSON保存・印刷可。

## 計算仕様
単一の中綴じ冊子を外側から面付けし、課金単位でページを分割する。必須を含む単位を先に選び、残りの単位を重要度合計の降順で選ぶ。各単位の費用が等しく加算的なので、この条件で点数最大化は厳密。必須単位数が上限超過なら成立不能。費用=部数×(カラー単位数×カラー単価+その他単位数×モノクロ単価)。全希望維持との比較を出す。面付けマップの表裏ラベルはその面のカラー内容の有無で、用紙課金モードの個別面の料金ではない。

## 検証
- `node test.cjs`：独立ビットマスク全探索720ケース一致、固定例、左右綴じ、必須超過、80ページ、無効入力の検証合格。
- `python test_browser.py`（既存Playwright/Chromium）：実HTMLの操作、結果無効化、成立不能、用紙モード、JSONダウンロード、無効入力、390px幅、外部HTTP要求・JS例外0件を確認。file URL は管理制限でブロックされたため set_content による検証。
- サンプル（12ページ・100部・片面10/50円・カラー上限3）：全希望6片面・30,000円 → 3片面・18,000円、希望点19/29。必須カラー維持。

## 制限・重複確認
単一中綴じ・均一単価モデルのみ。PDFの解析、色変換、実印刷、特殊紙・別表紙、印刷機の自動カラー判定、実見積もりは未検証。重要度は主観尺度。登録・外部API・入力送信なし。直近の会話内作品およびリポジトリの imposition/booklet/saddle/colorfold/print budget コミット検索に直接重複なし。apps一覧はコネクタがディレクトリ取得非対応のため網羅照合不可。
