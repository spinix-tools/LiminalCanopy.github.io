# ChapterRelay v1.0 — チャプター再同期
2026-12-01 / 静的HTML、外部依存なし。index.htmlをブラウザで開く。

## 対象・選定理由
ポッドキャスト制作者、動画編集者、講座制作者。音声の切り詰めや広告の差し替え後、既存の目次を再利用する手間を減らす。日本のstand.fmは説明欄のタイムスタンプ、LISTENは外部JSONの取り込みを提供。海外のBuzzsprout、PodChapters、AudioWrenchはチャプター編集・出力を提供し、Castは文章にアンカーを付けて編集に追従する。需要の存在を示唆するが市場規模や支払意思は未調査。

## 差別化仮説・使い方
音源・文字起こし不要で、既存の章と編集リストだけから再同期する独立ツール。時刻は整数ミリ秒。編集は元時間座標の半開区間[start,end)、差し替え長を指定。区間内の章は意味上の位置を推測せず要確認、終了境界は残存音声、挿入境界では元音声を挿入後へ移動する。重複区間・同じ開始時刻を拒否。出力はLISTEN形式JSON、時刻TXT、全診断JSON。要確認を明示的に除外するまで章出力を停止。最大300章・300編集、各尺7日以内。音源編集、実際の内容同期、可変長の動的広告、並べ替え、速度変更、実サービスへのアップロードは対象外。TXTの各配信サービスでの直接対応は未確認。個人情報・秘密を入力する必要はない。データは外部送信・永続保存しない。

## 市場・競合資料（2026-12-01確認）
- https://help.stand.fm/03-26
- https://listen.style/api-docs/chapter-import
- https://coruzant.buzzsprout.com/help/61-chapter-markers
- https://podchapters.com/
- https://audiowrench.com/tools/podcast-chapter-maker
- https://mubert.com/tools/cast/ja/features/podcast-chapters
- https://learn.acast.com/en/articles/5205033-understanding-and-inserting-ad-markers

## 検証
`node test.cjs`：独立した配列編集参照500ケース・10,000章の照合、7不正入力、300章・300編集、サンプル・出力の検査に合格。`python test_browser.py`：Chromiumで実HTMLをset_contentして操作、3種実ダウンロード、旧結果無効化、HTML非実行、不正入力、390px横溢れ、JS例外・HTTP要求0件を確認。file URLは環境の管理制限で未確認。実音源・配信環境・市場性は未検証。
サンプル：600秒→545秒、6章のうち4章再同期、2章要確認。既存専用ブランチのapps一覧とpodcast、chapter timestamp、ad insertion、チャプターのコミット検索を確認。全ソース照合は未実施。
