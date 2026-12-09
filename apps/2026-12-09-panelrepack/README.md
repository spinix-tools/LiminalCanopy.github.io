# PanelRepack — 展示パネルの再梱包計画

2026-12-09 / MVP / 単体HTML。index.htmlをブラウザで開く。外部API・登録・外部通信不要。

## 対象・選定理由
展示会担当者、写真展・学生展の出展者、パネル・額装品の管理者。撤収時などに既存の箱を再利用する際の割当を支援する。
国内にはTETRA（箱詰め3D、アプリ内購入）や青空プロトラボ（市販箱・自前箱の3D比較）、額縁用特注箱（インザボックス）がある。海外にはArtsInterstices（美術品の箱寸法・容積重量計算）、Museum Services（複数作品の梱包判断）がある。需要の間接証拠であり、売上・支払意思は未確認。
差別化仮説：汎用3D箱詰めでなく、平行積み・仕切り・同梱グループ・各箱1個の有限在庫に限定し、全点収納できない場合も収納点数最大、コスト最小、使用箱数最小の順で厳密な割当を返す。未割当の単独不適合と割当競合を区別する。

## 操作とモデル
パネル12点、箱8個まで。サンプルを編集し計算。整数mm、箱コストは共通単位。パネルごとに面内90度回転の可否を指定。同じグループのみ同梱。箱の必要奥行=厚さ合計+片側余白×2+仕切り厚×(点数-1)。全パネルが箱の面内寸法にも適合すること。部分集合DPによる厳密最適化（このモデル内）。JSON出力・印刷。例：5点/2箱/800コスト。
重量・耐圧・隙間固定・輸送安全・送料・任意3D配置は対象外。安全に重ねられる物だけを登録。実物で確認すること。入力は永続保存しない。英数字IDを使用し、個人情報を入力しないこと。

## テスト
`node test.cjs`：固定例、独立全列挙250件、不正入力5件、最大12点/8箱に合格。
`python test_browser.py`：Chromium（Playwright、/usr/bin/chromium）でHTML直接読み込み、入力変更、旧結果無効化、不正入力、初期化、JSON実ダウンロード、390px横溢れ、外部HTTP要求・JS例外0件を確認。実梱包、印刷実行、他ブラウザ、file URL起動は未検証。
重複確認：会話履歴、crate/artwork/packing/梱包のコミット検索、mainとの差分先頭300ファイルに直接重複なし。apps一覧取得失敗のため網羅性なし。

## 調査先（2026-12-09）
- https://apps.apple.com/jp/app/id6822309334
- https://aozora-protolab.com/tools/ec-packing/
- https://www.in-the-box.jp/page/art-frame-order
- https://artsinterstices.com/business/shipping-calculator/
- https://www.museumservices.org/services/crating-packing
