# MeridianBBox — 180°境界監査

2026-11-30 / MVP。GIS・地図API・衛星データの開発者、QA担当向け。経度±180°をまたぐ点群の検索範囲を、通常のmin/maxと比較する。`index.html` をブラウザで開く（外部依存なし）。CSVまたは2D GeoJSONの点群を貼り付け、既存bboxがあれば併せて検査。JSONを保存できる。

## 選定理由・差別化仮説
- 国内需要の兆候：ArcGIS Pro日本語資料は180°境界をまたぐ描画の課題を説明。https://pro.arcgis.com/ja/pro-app/3.2/help/mapping/properties/allow-dateline-panning.htm
- 国内関連：国土地理院は測量成果の境界座標入力支援を提供。https://www.gsi.go.jp/KOUKYOU/sokuryosidou41017.html
- 海外：RFC 7946 §5.2 は180°横断bboxを定義。https://datatracker.ietf.org/doc/html/rfc7946#section-5.2
- 競合：Turf bbox はmin/maxを返す（既存bbox利用も可）。https://turfjs.org/docs/api/bbox
- 直接競合：bboxkit は最短経度区間・分割を実装するPythonライブラリ。https://pypi.org/project/bboxkit/0.1.1/

最短区間そのものは新規発明ではない。差別化仮説は日本語・インストール不要で、既存bboxの点の欠落を番号付きで報告し、同一の点群で経度幅と分割検索を監査できること。検索流入・回帰テストへの活用を想定。需要規模、支払意思、競合の全機能は未検証。

## モデル・制限
点群1〜5,000点、経度[-180,180]、緯度(-90,90)、小数6桁まで。100万文字まで。整数マイクロ度で経度を循環順に並べ、最大の空白区間の補集合を最短区間とする。同率なら非横断、次いで西端が小さい候補を採用。±180°を同一視し、数値範囲検索用の分割bboxでは必要に応じ境界のみの別検索も提示する。閉区間・経度緯度の順序を前提とし、検索結果は重複排除が必要。経度幅は面積・通信費ではない。線・面・極点・3D・投影座標・実際のAPI検索は非対応。入力の外部送信・自動保存・課金なし。個人を特定する座標を入力しない。

## 検証
- `node test.cjs`：固定チェック、独立した循環端点全列挙との500生成ケース照合、分割bboxの点包含、5,000点上限を通過。
- `python test_browser.py`：既存環境のPlaywright/Chromiumで同一HTMLをインライン読込（file://は環境で拒否）。サンプル357°→5°、既存bboxの欠落1点、GeoJSON、JSONダウンロード内容、入力変更時の無効化、不正入力、クリア、390px幅、JS例外・HTTP(S)要求ゼロを確認。
- 重複確認：専用ブランチ328ディレクトリ名とantimeridian / GeoJSON / bbox のコミット検索を確認。直接の重複は見つからず。全既存コードの精査は未実施。
