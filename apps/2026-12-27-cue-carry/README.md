# Cue Carry / 照明キュー変更監査
2026-12-27 · MVP · index.html をブラウザで開く。登録・外部API・通信・永続保存なし。

**対象・選定理由:** 小劇場、学校演劇の照明担当、照明技術の学習者。国内では日本コーバンがキューの日本語教材を公開し、GONGがトラッキング対応照明卓を扱う。海外のETC EosはTrackとCue Onlyの違い、無料のETCnomadオフライン編集を提供。課題の存在の傍証であり、販売数・支払意思は未検証。
- https://lighting.coburn.jp/learn/cue1/
- https://gonginternational.jp/archives/product/etc-gio
- https://www.etcconnect.com/WebDocs/Controls/EosFamilyOnlineHelp/en/Content/04_System_Basics/Important_Concepts.htm?TocPath=System+Basics%7C_____1
- https://www.etcconnect.com/ETCnomad/

**差別化仮説:** 照明卓・ショーファイルを使わず、同じ編集をTrack/Cue Onlyで並べ、後続の実効明るさと復元指示を可視化する軽量な教育・レビュー用ツール。競合に同等機能がないとは断定しない。専用ブランチappsの792項目名と関連18件のREADME冒頭を調査。CueRemapはDMX属性移行、CueRefsはキュー番号参照、CueMoriは進行時間。本作は明るさの継承。全コード比較は未実施。

**操作:** CSV先頭行はcue,チャンネル名…、各行はキューIDと0〜100の整数または空欄/-。引用符なし、最大300キュー×32ch、初期値0。行順に展開し明示値で継承停止。同一値の明示も停止。1セル編集を比較。Cue Onlyは必要なら直後の継承セルに元の値を明示。表の★は編集後の明示値。変更行フィルター、両方式CSV保存、印刷。実際の卓の全仕様（ブロックフラグ・フェード・複数リスト等）は再現せず、DMX出力も行わない。

**検証:** `node test.cjs`：独立後方探索参照1000ケース、固定例・CSV往復、6不正入力、300×32境界合格。`python test_browser.py`：ChromiumにHTML直接挿入し、初期結果・フィルター・CSV実保存と内容・入力変更・不正入力・リセット・390px横溢れなし・JS例外/HTTP通信0を確認。file URLは管理ポリシーで拒否。実機・他ブラウザ・印刷結果は未検証。
