# DriftWitness / 別録り音声の同期検算 v1.0
2026-12-11 | 日本語 | 単体HTML・オフライン

## 対象・選定理由
動画編集者、ポッドキャスト制作者、映像学校。長時間の別録りで冒頭と終盤がずれる実務課題がある。国内の解説（2026-12-02）と海外の補正ツールを確認。市場規模・支払意思は未検証。
- 国内: https://store.mvisualsonline.com/blog/video-audio-sync-drift
- 国内: https://omniweb.jp/m99/
- 海外: https://audiowrench.com/tools/audio-sync-drift-corrector （多点相関・回帰・音声補正）
- 海外: https://github.com/groundroot/audio-drift-sync （線形/非線形の補正）
- 海外: https://www.calculatorpro.com/calculator/audio-clock-drift-calculator/ （2点の計算）

## 差別化仮説
音声アップロードや自動補正ではなく、手入力の各同期点の誤差上限を守る固定オフセット/一定ドリフトの成立性、許容傾きの全範囲、任意時刻でのずれ範囲を検算。1点除外で成立する候補も示す。既存610項目の名称と関連5件のREADMEを確認（全コード比較は未実施）。

## 操作・モデル
index.htmlを開き、基準秒,別録り−基準ms,誤差上限ms を1行ずつ入力（2〜50点、1秒以上の昇順、0〜86400秒）。検算し、JSON保存可。ずれ y=b+s*t、各点の y±e に収まる線を探索（sは±10ms/s＝±10000ppm）。ペアごとの不等式から傾きの共通範囲、包絡線の折点から予測上下限を求める。代表線は傾き・切片の中点。初期例：44.4444〜55.5556ppm、900秒で60〜70ms。矛盾例は3行目の除外で整合。誤差は硬い上限で統計的信頼区間ではない。原因特定・録音修復・波形照合・未観測点の保証はしない。外挿は警告。浮動小数点計算。外部通信、登録、追加課金、個人情報収集なし。

## 検証
`node test.cjs`：独立半平面頂点列挙400ケース、異常入力6件、サンプルと50点境界が合格。`python test_browser.py`（PlaywrightとChromium）：両サンプル、入力変更後の結果非表示、外挿警告、JSON実ダウンロード、390px横溢れなし、JS例外・HTTP要求0件。file URLは管理者制限で失敗しHTML直接読み込みで代替。実録音・他ブラウザ・商用需要は未検証。
