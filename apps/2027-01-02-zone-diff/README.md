# Zone Diff — サンプラー割当の差分監査
2027-01-02 / MVP 1.0。`index.html` をブラウザで開く。外部依存・通信・登録なし。

## 対象・市場・差別化仮説
自作サンプラー音源の制作者、DTM・ゲーム音響担当。国内向けの Logic Pro、Kontakt、海外の HALion はキーとベロシティによるゾーン編集を提供する。関連需要の定性的な傍証であり、市場規模・支払意思は未検証。ゾーンの編集や自動生成ではなく、編集前後の全打鍵条件を比較し、割当消失・追加・変更の具体的証拠を出す回帰検査を差別化仮説とした。
- 日本: https://support.apple.com/ja-jp/102060 ; https://support.minet.jp/portal/ja/kb/articles/kontakt-classic-view
- 海外: https://docs.native-instruments.com/ni-tech-manuals/kontakt-manual/en/classic-view ; https://www.steinberg.help/r/halion/7.5/en/halion/topics/mapping_zones/mapping_editor_r.html
- 重複: apps 933項目名と関連README 4件を確認。Root Atlas（録音計画）、Layer Guard（層を維持したベロシティ変更）、Layer Intent（希望層への補正）、Velocity Bridge（鍵盤校正）とは異なる。全コード比較なし。

## 操作・計算
A/B各128ゾーンまで、ID,最低キー,最高キー,最低velocity,最高velocity,ルートキーの6列を入力。キー0–127、velocity 1–127、両端を含む。各打鍵に対し ID@root の多重集合を比較（行順不問、重複数は保持）。色別マップ、打鍵詳細、次の差分、差分CSVを提供。初期例1524条件中、同一1134、消失6、変更384、新規0。Bの複数割当64条件は変更384の一部。重複は欠陥とは限らない。IDの対応は利用者が管理する。実ファイル・SFZの直接読込・音声・RR・CC・クロスフェード・音量等は対象外。音源再生の等価性は保証しない。

## 検証
`node test.cjs` 412アサーション合格（100生成条件×4、固定・異常12）。全打鍵の直接フィルタ参照、分類・総数・A/B反転を検査。初回に期待値が重複条件を二重計上していたため修正。Chromium/PlaywrightでHTML直接読み込み、初期集計、詳細・次の差分・マップクリック、CSV実保存390行、同一化、異常入力・旧結果無効化、自己テスト、390px幅、JS例外・HTTP通信なしを確認。実DAW・実音源・他ブラウザ・最大負荷・file://起動・市場性は未検証。架空IDのみ、保護音源取得・個人情報収集・追加課金なし。
