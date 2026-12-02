# ExtrudeGuard / アトラス余白監査 v1.0
2026-12-02。対象：2Dゲーム開発者、ドット絵素材制作者、アセットQA担当者。index.htmlをモダンブラウザで開く。登録・外部API・依存ライブラリ不要。

## 市場・選定理由
- 国内向け：Unity日本語版はスプライト間のパディングと低ミップレベルでのにじみ防止を説明している（https://docs.unity3d.com/ja/2023.2/ScriptReference/Sprites.AtlasSettings-paddingPower.html ）。
- 海外：TexturePackerはパッキング時のextrudeとpaddingに対応（https://www.codeandweb.com/texturepacker/documentation/texture-settings ）。ToolsFYIは座標上の余白を監査するがピクセルを検査しない（https://www.toolsfyi.com/tools/design-tools/sprite-atlas-geometric-padding-clearance-audit ）。Sprite Toolsにもシートのbleed検査がある（https://github.com/trebeljahr/sprite-tools ）。
- 差別化仮説：完成済みPNGの外周を、指定フレームの最近接境界ピクセルと照合し、他枠や複数の外周と競合する位置は変更せず、それ以外の不一致のみ修正したPNGを出す。再パック不要の納品前QAを狙う。競合の全機能、需要規模、支払意向は未検証。
- 重複調査：会話内の直近作品と比較し、リポジトリのatlas/extrude/sprite/bleedコミット検索は各0件。専用ブランチのapps一覧は取得できず、網羅照合は未実施。

## 操作・仕様
PNG最大1024×1024・10 MiB、最大128枠。JSON配列の各枠にname,x,y,w,hを指定（左上原点、整数、回転なし）。外周幅1〜8px。各外周の一致・不一致・競合・画像境界外を分類する。競合件数は枠ごとの延べ数。完全透明画素のRGBは比較しない。修正時は元の境界色を参照し、登録済みの枠本体と競合位置は変更しない。修正画像、検査画像、元画像を切り替え、PNGとJSONを保存できる。全フレームの登録が必須。未登録の素材は保護されない。

## テスト
- node test.cjs：独立ピクセル走査250ケースで分類・修正データを照合、修正後の再検査250ケース、不正入力4例、合格。
- python test_browser.py：Playwright/ChromiumのインラインHTML起動。サンプル46不一致→修正PNG実ダウンロード・再読込で0、JSONダウンロード、競合検出、旧結果無効化、不正入力、390px横溢れなし、JS例外・HTTP要求0件。file URLは環境の管理制限で直接起動未確認。

## 限界
指定された外周複製方式の監査であり、実ゲームのにじみ・安全なミップレベルを保証しない。回転枠、非矩形枠、圧縮、GPUフィルタリング、色空間、PNGメタデータの保存、透明RGBの完全保持、他ブラウザ、上限性能、実ユーザー評価は未検証。Canvasの復号・再符号化による半透明RGB丸めやメタデータ消失がありうる。元ファイルは上書きしない。画像は端末内で処理し、外部送信・追跡・自動永続保存なし。
