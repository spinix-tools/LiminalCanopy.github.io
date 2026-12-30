# Delay Rebase — パラレル遅延再計算
2026-12-30 / MVP 1.0。index.html をブラウザで開く。外部依存なし。

対象: DTM制作者、ミックスエンジニア、音響教材。プラグイン変更時の古い手動補正値の再使用で、分岐・合流の時刻差がどこに残るかを調べる。

市場・差別化仮説: 国内では Music Switch の遅延解説と Cubase 日本語マニュアルが補正・低遅延の課題を扱う。海外では Reason の並列チャンネル補正、Avid TimeAdjuster の手動補正、FL Studio の自動/手動PDCが既存。DAW内の補正機能と競合するが、変更前後の経路を手入力して旧設定再使用と再計算を比較し、接続別の変更量を監査する用途に限定する。需要規模、支払意思、競合全機能は未検証。
- https://music-switch.com/plugins/ja/guide/latency/
- https://www.steinberg.help/r/cubase-pro/15.0/ja/cubase_nuendo/topics/vst_instruments/vst_instruments_constrain_delay_compensation_c.html
- https://docs.reasonstudios.com/reason12/delay-compensation
- https://apps.avid.com/ProToolsHelp/version2026.4/enu/Content/Audio%20Plug-Ins%20Guide/Using_TimeAdjuster_for_Manual_Delay_Comp.htm
- https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_trackprops.htm

操作: 最大64ノード、256接続。ノードID・変更前後の整数サンプル遅延、接続、サンプルレート、任意の補正上限を入力。DAGをトポロジカル順に走査し、各合流の最遅到着に合わせる非負の接続ディレイを計算。上限付きは局所的な計画で大域最適性なし。各経路の最早/最遅を伝播し、未補正・旧補正・再計算を比較、JSON保存。初期例の出力時刻差は1024/768/0 samples、変更接続2件。全入力同時・固定整数遅延・各接続で補正可能と仮定。DAW固有PDC、フィードバック、サイドチェイン、実音の位相・遅延測定は対象外。複数出力は各出力内の差の最大値であり、出力間同期は保証しない。外部通信、音源使用、個人情報収集、有料APIなし。

検証: node test.cjs 309ケース合格（300生成DAGの明示経路列挙による4条件の検算、固定・異常9件）。python test_browser.py はChromiumでHTML直接挿入、初期結果、JSON実ダウンロード、上限、循環拒否、入力変更、初期化、390px横溢れなし、JS例外・HTTP要求ゼロを確認。実機・他ブラウザは未検証。既存875項目名と関連README9件を確認したが全コード比較は未実施。
