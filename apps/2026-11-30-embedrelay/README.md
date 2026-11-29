# EmbedRelay / フォント埋め込み差分監査

## 対象・選定理由（2026-11-30）
DTP・印刷入稿担当者、文書テンプレート制作者、フォント更新担当者。日本語版Adobeの解説ではPDFの埋め込み・サブセット化とメーカーによる制限が実務上の論点。海外にはローカルのフォントメタデータ・埋め込みフラグ検査ツールが複数存在する。需要の兆候であり、市場規模・利用率・支払意思は未検証。
- 国内向け: https://helpx.adobe.com/jp/acrobat/desktop/create-documents/explore-advanced-conversion-settings/font-handling-distiller.html
- 海外: https://onlinefontviewer.com/font-license-checker/ （埋め込み情報・一括監査）
- 海外: https://madegooddesigns.com/tools/font-metadata-inspector/ （メタデータ検査）
- 海外: https://fontdrop.info/ （フォント比較・メタデータ）
- 実装仕様: https://learn.microsoft.com/en-us/typography/opentype/spec/os2

## 差別化仮説
旧版と新版の記録を、用途3種×埋め込み方式2種の6条件で比較し、新規抵触・解消・変化なし・判定不能を分離する。単独のフラグ表示ではなく更新前の納品工程の検収に特化。既存326ディレクトリ名、fsType/embedding/font のコミット検索、GlyphDelta・PrintFitのREADMEを確認。GlyphDeltaは収録文字の差分でライセンス非対応。全既存コードの網羅照合・独占性の証明ではない。

## 起動
index.htmlをブラウザで開く。架空の初期例を操作、または旧・新のTTF/OTF/TTC/OTCを選択（各40 MiB、最大64フェイス）。フェイスは手動対応付け。用途と全体/サブセットを選択し6条件の差分を確認、監査JSONを保存。OS/2 v0–5のfsType解釈、旧版の上位ビット無視・複数許諾ビットの扱いに対応。フォント本体、ファイル名、名前テーブルはレポートに含めない。通信、登録、外部依存、永続保存なし。

## テスト
- `node test.cjs`: 全65536フラグ×6版×6条件=2,359,296判定を独立した真理表と照合し一致。固定12件合格（合成sfnt/TTC、異常オフセット、欠損、比較）。
- `python test_browser.py`: Chromiumで架空サンプル、ファイル選択、TTCフェイス選択、JSON実ダウンロード、不正入力、リセット、390px幅、JS例外0、HTTP要求0を確認。file://は環境制限で拒否されたため同一HTMLのインライン読込で実施。Node.js、Python、Playwright、Chromiumが必要。

## 制限
fsTypeの記録上の抵触のみ。契約の解釈、Webフォント、ビットマップ埋め込み、実際のPDF出力、字形、同一書体の保証、完全なフォント構造検証、WOFF/WOFF2は対象外。実フォントによる実務検証は未実施。フォント変更機能なし。契約・メーカーへの確認を代替しない。
