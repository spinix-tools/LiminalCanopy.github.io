# Diode Budget — 同時押し設計監査 / MVP 1.0
2026-12-28。`index.html` をブラウザで開く。外部依存・登録・外部通信・キーログ・永続保存なし。

## 対象・選定理由
自作キーボード、マクロパッド、電子工作の試作担当。特定の同時押しの誤検出対策を事前検討する。国内のキーエンス・ケレスソフトの技術資料、海外のQMK文書、既存の検査ツールが課題の実在を示す。需要の定性的な傍証であり、利用者数・支払意思は未検証。
- 国内: https://www.keyence.co.jp/ss/general/embedded-software/peripheral-drivers/key-matrix-scanning.jsp
- 国内: https://www.ceressoft.co.jp/special_keyboard_qmk.html
- 海外: https://docs.qmk.fm/how_a_matrix_works
- 競合: https://www.microsoft.com/applied-sciences/projects/anti-ghosting-demo （実機の認識確認）
- 競合: https://bdyne.us/tools/keyboard-matrix-ghost-check/ （ダイオードなしのゴースト予測）
- 競合: https://hardwaretheory.net/sim/keyboard-matrix （スキャン・ダイオードのシミュレーション）

## 差別化・操作
指定した複数の同時押し組を全て守る最少追加ダイオードの集合を厳密探索し、適用前後を比較。2〜6行・2〜6列、u=双方向、d=行から列への一方向、.=未実装。1行1組の座標を最大40組入力、押下されるuは最大12個。初期例は3組中2組にゴースト、11・22の追加で0組。組別可視化、提案適用、JSON保存。専用ブランチ814項目の名称と関連README11件を確認。MatrixWitnessは観測から単一故障を逆算する診断、ChordADCはADC抵抗公差。今回は既知配線に対する追加部品数の最適化。全コード・競合全機能は未比較、世界初とは主張しない。

## テスト・限界
`node test.cjs`：348/348（2×2の押下・配線240、独立到達性計算と最少数全列挙100、固定2、不正入力6）。Chromiumで初期表示・組選択・JSON実ダウンロード・提案適用・入力変更時の結果無効化・不正入力・復元・390px横溢れなし・HTTP通信/JS例外ゼロを確認。環境のfile URL制限によりHTML直接挿入で検証。理想有向グラフ、行駆動・他行高インピーダンス、全交点の生スキャン（未実装交点も含む）。指定外の組、回路電気特性・逆向きダイオード・ファームウェアの抑制・USB制限・実機安全性は保証しない。最少追加は指定組のみの条件で、全キーにダイオードを付ける設計を否定しない。実機・他ブラウザ・収益性未検証。
