# WallChapter / 展示の壁割り
2026-12-09 | MVP | 日本語・英語補助表示

## Target / Why
写真展・個展・学校展示の主催者。国内では展示配置ツール ArtHang（調査時1,500円）や無料Kakeru、海外ではHangcalcやGallery Wall Plannerが提供されている。需要の存在を示す間接証拠だが、利用者数・支払意思は未検証。
- https://apps.apple.com/jp/app/arthang/id6780148256
- https://kakeru-art.space/
- https://hangcalc.com/
- https://www.openworkstand.com/gallery-wall-planner

## Difference / 使い方
一般的な自由配置・等間隔計算とは異なり、複数の壁への連続区間割当を自動探索。作品順・分割禁止境界を守り、全壁の最小余白を最大化する。確認した競合ページに同一機能は明示されていないが、独自性は仮説。index.htmlを開き、壁幅を1行1面、作品幅と次作品との連作フラグを1行1点入力し計算。CSVで左端・中心位置を出力可能。初期例は3壁7点、最大化された最低余白212.5mm、希望300mmは不達。

## Model / Limits
各壁に1点以上、両端と作品間は同じ余白、壁順・作品順固定。幅はmmの整数。動的計画法 O(壁数×作品数²)、目的値は各壁の均等余白の最小値。複数最適解の列挙なし。最大12壁60点。CSVは小数2桁丸め。高さ・障害物・耐荷重・施工の安全性は評価しない。画像・個人情報入力機能、通信・有料APIなし。

## Tests
`node test.cjs`: 独立全列挙600件との一致、復元制約、異常入力5件、CSV行数、最大規模合格。
`python test_browser.py`: ChromiumでHTML直接読み込み、初期表示、再計算、旧結果無効化、CSVダウンロード、不成立、不正入力、リセット、390px幅、外部HTTP要求とJS例外ゼロを確認。file URL、印刷、他ブラウザ、実展示は未検証。

## Duplicate check
会話履歴とGitHubコミット検索 gallery / exhibition / wall layout / HangSpan に直接重複なし。apps全一覧はディレクトリ取得非対応で未確認。直接git通信はDNSエラー。
