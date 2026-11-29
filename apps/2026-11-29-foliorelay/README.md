# FolioRelay — 索引ページ移植 / Index page remapper
2026-11-29 / v1.0

## 対象・選定理由
改訂版・増補版を作る出版社、編集者、技術マニュアル担当者、独立索引者。国内では東海共同印刷が校了後の索引校正負担を課題に挙げ、JAGATも索引組版を解説している。海外ではCindexの参照調整、Bookhouseのページ番号オフセットなど実務上の需要を示す既存機能がある。市場規模・検索数・有料需要は未測定。
- https://www.tkp.co.jp/service/edit/index_up
- https://www.jagat.or.jp/archives/9335
- https://www.opencindex.org/about-cindex/features/
- https://www.bookhouse.com.au/article/indexpagenumbering
- https://helpx.adobe.com/jp/indesign/desktop/indexes-and-references/create-an-index/generate-and-format-an-index.html

## 差別化仮説
埋め込みマーカーがない既存の索引に対し、旧ページの明示的な並べ替え・挿入・削除を一度に適用。範囲をページ集合として移植し、挿入ページを誤って参照範囲に含めず、消えた参照は別欄に残す。既存競合にも番号調整があり、独占的機能とは主張しない。ブラウザ内の軽量な監査・TSV/JSON出力を差別化とする。過去の会話の制作案とGitHubコミット検索（index locator、repagination、page remap、索引）で直接の重複は見つからなかった。全ブランチ・全既存ソースは未照合。

## 起動・仕様
index.html をブラウザで開く。新版の順序を旧ページの範囲と +挿入数で入力。索引は1行1項目、見出しと半角ページ指定をタブ区切り。計算・監査後にTSV/JSONを保存。最大10,000ページ、1,000項目、延べ20万参照展開。削除・重複・範囲外を明示する。本文の再流し込み、ローマ数字、短縮範囲、索引内書式や相互参照は非対応。新ページの内容や参照の妥当性は人手で確認する。入力はメモリ内のみ、外部API・通信・課金なし。

## テスト
`node test.cjs`：固定・拒否アサーション、10,000ページ、独立集合照合300/300合格。`python test_browser.py`：Chromiumでサンプル、TSV/JSONダウンロード、重複拒否、旧結果無効化、HTML非実行、390px幅、JS例外/外部HTTP要求0を確認。環境のfile://制限により同一HTMLをインライン読み込み。実編集案件・他ブラウザは未検証。
