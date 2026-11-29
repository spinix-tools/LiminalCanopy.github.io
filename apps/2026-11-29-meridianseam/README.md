# MeridianSeam / 経度180°分割
2026-11-29 · MVP v1.0

**対象:** 地図アプリ開発者、GIS担当者、海洋・航空データの可視化担当者。短い経度方向への移動を想定した線データが地図の反対側に描画される問題を修正する。

**選定理由・市場仮説:** RFC 7946 §3.1.9 が180°子午線での切断を推奨。日本語版QGISには測地線分割があり、全国Q地図はブラウザ内GeoJSON編集を提供。海外ではPython antimeridianとgeojson.ioが存在する。需要の技術的根拠はあるが、利用者数・有料需要は未計測。

**差別化仮説:** インストール不要・線専用の前後プレビュー、ジャンプ件数、分割数、属性保持、監査JSONを一画面で提供。QGISの楕円体計算とは異なり経緯度平面の線形補間に限定。既存機能との差は作業手順の短縮であり、世界初とは主張しない。既存appsディレクトリ315件とantimeridian・GeoJSON・日付変更線のコミット検索（0件）を確認。全README・全コードは未照合。

**使い方:** index.htmlをブラウザで開き、サンプルまたはGeoJSONを入力して分割・監査。修正済みGeoJSONと監査JSONを保存。依存ライブラリ、サーバー、外部API、登録、送信なし。2MB・20,000頂点まで。LineString / MultiLineString、Feature / FeatureCollection（線のみ）。座標は経度・緯度・任意の高度。属性とIDは保持、bboxは除去。±180°の境界上の点を考慮し、差がちょうど180°の線分は拒否する。

**テスト:** node test.cjs: 固定17ケース・乱数500ケース合格（短経度方向の座標空間長保存、出力に180°超のジャンプなし、冪等性）。python test_browser.py: Chromiumでサンプル、ファイル入力、2種類のダウンロード、旧結果無効化、不正入力、HTML非実行、390px幅、JS例外・外部HTTP要求0件を確認。環境のfile://制限により同一HTMLをインライン読み込み。実GIS連携は未検証。

**制限:** ポリゴン、混在ジオメトリ、独自CRS、測地線、長い経度方向の意図は対象外。高度は線形補間。bbox以外の外部メンバーの整合性は未検査。個人の位置履歴・秘密情報を入力しないこと。実データの地理的意図を確認すること。

**参照（2026-11-29確認）**
- https://www.rfc-editor.org/rfc/rfc7946.html#section-3.1.9
- https://docs.qgis.org/3.44/ja/docs/user_manual/processing_algs/qgis/vectorgeometry.html
- https://qchizu.jp/open-spatial-files/
- https://pypi.org/project/antimeridian/
- https://github.com/mapbox/geojson.io
