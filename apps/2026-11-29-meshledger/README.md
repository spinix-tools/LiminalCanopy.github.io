# MeshLedger — STL面差分監査
2026-11-29 / MVP / 日本語UI

## 対象と選定理由
3Dプリント受託、CAD担当、個人メイカー。修復・再出力後に、元の三角形がどれだけ残ったかを検査する。国内のSTL Preflight、海外のMeshTuneは検査・修復需要の存在を示す。Vertessia、InspectMesh、Autodesk Netfabbは前後の表面距離比較を提供する。市場規模・検索量・支払意思は未検証。
- https://www.avantage.co.jp/products/software/stl-preflight/
- https://meshtune.com/
- https://vertessia.com/mesh-compare
- https://www.inspectmesh.com/stl-compare
- https://help.autodesk.com/cloudhelp/2026/ENU/NETF/files/GUID-92954AFB-ED8D-41A2-928B-B55C4B4C32AA.htm

## 差別化仮説
表面距離ではなく、三角形の多重集合を比較し、同じ向きの保持・頂点順反転・削除・追加を区別する独立監査。面番号と座標をJSONで記録する。再三角形化や座標変更は削除・追加として扱う。競合に同機能がないことまでは確認していない。既存320件のディレクトリ名とSTL・mesh・triangleのコミット検索で直接重複を確認せず（全ソース未照合）。

## 起動・仕様
index.htmlをブラウザで開き、2つのSTLを選択、またはサンプルを実行。各12MB・50,000面以内。ASCIIは行単位の標準的な構文に限定。ASCII座標はfloat32化、-0は0に正規化。面順・循環頂点順・保存法線は無視し、同方向の一致を優先して逆方向を照合する。重複面は個数を保存。退化面数は参考値（浮動小数点の外積ゼロ判定）。同一座標系が前提。距離・整列・自己交差・水密性・印刷可否・実形状の等価性は判定しない。通信・登録・有料API・永続保存なし。

## テスト
`node test.cjs`：固定9チェック、生成300ケース合格（面数保存、循環順、反転、重複、ASCII/binary解析、不正入力、50,000面比較）。`python test_browser.py`：Chromium同一HTMLのインライン起動（環境でfile:アクセスが拒否）、サンプル、ファイル入力、不正入力、旧結果消去、JSONダウンロード、390px表示、JS例外・外部HTTP要求なしを確認。実CADの修復データ・他ブラウザ・実機印刷は未検証。ブラウザテストにはPlaywrightと/usr/bin/chromiumが必要。
