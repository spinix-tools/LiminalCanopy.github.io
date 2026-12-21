# RailPhase Witness — 鉄道模型の位相矛盾検算
2026-12-21 / v1.0。index.html をブラウザで開く。登録・外部通信・有料API・永続保存なし。

## 対象・市場・差別化仮説
二線式鉄道模型のレイアウト設計者・運転会担当。国内では[TOMIX NXF2023](https://layouter.tomytec.co.jp/manual/ref/layout/dlg/feeder/index.html)が極性試験とリバース線の問題を解説。海外では[NMRA](https://www.nmra.org/beginners-guide-part-5-adding-power)が逆転ループの短絡問題を説明し、[Locodex](https://locodex.app/docs/polarity-and-wiring)と[LiveRail](https://liverail.io/features)は配線・極性の設計支援を提供する。既存CADを代替せず、接続表だけで矛盾閉路の証拠と単独制約除去の全候補を出す独立検算に絞る。検索語「鉄道模型 リバース線 極性 チェック」「model railway polarity graph」。市場規模・支払意思・競合の全機能は未検証。

## 操作とモデル
1行「A B S/R/G」、最大200接続・100区間。S=同相、R=逆相、G=切離し（制約なし）。区間ごとの基準方向を固定する。BFSで二値位相を割り当て、矛盾成分ごとに奇数個のRを含む閉路を1例提示する。各有効接続を1本ずつ除き全成分を再検査し、矛盾が完全に消える候補だけを列挙する。元モデルに矛盾がない場合は比較不要。自己接続・並行接続対応。JSON保存可。初期例は矛盾成分1・単独除去候補3、独立矛盾2例では候補0。

## テスト・限界
`node test.cjs`：600生成グラフを独立二値全列挙と照合（単独除去候補・閉路の逆相奇偶性も確認）、固定/異常/境界13件合格。`python test_browser.py`：Chromium HTML挿入、2例、入力変更、正常・異常、JSON実保存、消去、390px、JS例外・外部HTTP要求0件を確認。file URLは管理者ポリシーにより拒否。実機・他ブラウザ未検証。入力モデルだけの検査であり、実際の配線・絶縁箇所・通電の指示や安全保証ではない。ポイントの切替、フィーダー、車輪橋絡、電流・機器仕様は対象外。

## 重複検査
専用ブランチ759項目名と関連READMEを確認。印刷倍率案はPrintFit・ScaleWitnessと重複のため棄却。ハンドベル案も関連作多数のため見送り。RailSpliceは線路端点、RailNestは留置割付。本作は接続グラフの位相制約検査。全ソースの網羅比較は未実施。
