# NDEF Headroom / NFCタグ案の容量横断監査
2026-12-27 / v1.0. index.html を開く。依存・登録・通信・永続保存なし。秘密情報・個人情報は入力しない。
## 対象・市場・差別化
展示、販促、印刷会社、NFCタグ制作担当。国内のイーガルドはスマートポスター等にNTAGを提供。NFC ToolsはGoogle Playで1000万以上のDL表示（世界全体の累計であり日本の規模ではない）。NFC TagForgeは書込み前容量確認・バッチに対応するため直接競合。ハードウェア不要で複数メッセージ案を比較し、3タグの共通適合、圧縮前後、実バイト内訳、予備領域を一画面で監査する点で差別化を仮説化。需要規模・支払意思・競合全機能は未検証。
- https://www.e-garde.co.jp/product/iccard/ntag/
- https://apps.apple.com/jp/app/nfc-tools/id1252962749
- https://play.google.com/store/apps/details?id=com.wakdev.wdnfc
- https://apps.apple.com/jp/app/nfc-tagforge/id6844389079
- https://www.wakdev.com/en/apps/nfc-tools-se-android.html
## 操作・モデル
最大300行、4列TSV（案ID、U/T、言語、値）。同じIDを1メッセージにする。UはASCII http(s)文字列、言語は-。TはUTF-8、ja/en/en-US等の限定言語タグ。Uの4種類のHTTP(S)接頭辞を圧縮し、非圧縮とも比較。SRはpayload<=255、TLV長255以上は3バイト長、終端FEを必ず含む。NXPのCC初期値144/496/872 Bを使用。予備領域は手動で差引く（その配置や内容は生成しない）。16進表示とJSON保存。65534 Bを超えるNDEFはTLV化不能とする。入力URLの有効性・正規化・読み書き・実機対応・ロック・予約メモリ自動推定は対象外。
- https://docs.nxp.com/bundle/NTAG213_215_216/page/topics/capability_container_cc_bytes.html
- https://ndeflib.readthedocs.io/en/stable/records/uri.html
- https://ndeflib.readthedocs.io/en/stable/records/text.html
- https://nrfconnectdocs.nordicsemi.com/ncs/latest/nrfxlib/nfc/doc/type_2_tag.html
## 検証
JS計算関数を直接実行: 21/21 合格（既知URIバイト列、UTF-8日本語/絵文字、SR/TLV境界、144B境界、予備、複数レコード、共通候補、圧縮、300行、TLV超過、不正入力6件）。同梱test.jsもNode.jsで再実行し合格。Chromium（HTML直接読み込み）で初期値107/134 B、案選択、予備11 Bで213から215への変更、旧結果無効化、JSON実ダウンロードと内容照合、不正入力、初期化、390px幅、JS例外・外部HTTP要求0を確認。file://は環境ポリシーで拒否。実機・他ブラウザは未検証。既存802項目名、QRBlockLab・GTINRelay・LabelRelayのREADME冒頭を確認。全コード比較は未実施。
