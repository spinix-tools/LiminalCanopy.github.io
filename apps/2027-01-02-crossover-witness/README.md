# Crossover Witness — 3帯域再合成の位相監査
2027-01-02 / MVP 1.0。index.htmlをブラウザで開く。外部依存・登録・録音・音源取得・追加APIなし。

対象: DTM制作者、DSP開発初学者、音響教育者。国内ではDirigentのFabFilter Pro-MB紹介、ミュージックランドKEYの33,000円（税込）掲載が位相モードを備えた有料製品の存在を示す。海外ではAudioMapがクロスオーバー合算予測、Sonore SDKが多帯域LR4のオールパス補償を扱う。差別化仮説: 3帯域の段階的分割で生じる振幅変化、補償で回復する振幅、補償後の原音との並列合成で再発する相殺を一画面で比較し、試聴・CSV出力する教育・設計前診断ツール。既知のDSP原理の応用であり新規原理・競合に対する唯一性は主張しない。需要規模、支払意思、競合全機能は未検証。
- https://dirigent.jp/fabfilter/pro-mb
- https://www.musicland.co.jp/fs/musiclandkey/dtm-rec-pa/fbfiltr-pro-mb
- https://www.audiomap.io/support/crossovers
- https://sonore.dev/docs/api/dsp/crossover/

使用: 40〜8000 Hzの第1分割、これより高く16000 Hz以下の第2分割、ウェット0〜100%を指定。アナログ理想LR4の L=1/(1-r²+j√2r)², H=r⁴L, A=L+H を用いる。未補償 L1+H1×A2、補償済み A1×A2、並列 (1-w)+w×A1×A2。20Hz〜20kHzの対数401点の最小値・グラフ・CSV、32合成正弦波の定常応答試聴（共通ゲイン・フェード）。初期例500/1800 Hz、50% wet: 最小値 −0.95 / 0.00 / −53.48 dB。有限格子であり連続最悪値ではない。0 dBの振幅は原音との波形一致を保証しない。実DAW、過渡応答、デジタル係数、スピーカー、聴覚的評価は対象外。

検証: node test.cjs 2006アサーション合格（500周波数条件の独立振幅・位相式、境界・不正入力）。python test_browser.py はChromiumのHTML直接挿入で入力変更、無効化、初期化、CSV実ダウンロード401行、試聴停止・自然終了、390px幅、JS例外・HTTP要求ゼロを確認。実聴、他ブラウザ、file://直接起動、実案件は未検証。専用ブランチ940項目名と関連README9件を確認。Comb Compassは遅延設計、Crossfoldはステム交差項、Delay Rebaseは経路遅延補正。本作はLR4の分割構造とDry/Wet合算。全ソース網羅照合は未実施。直接Git通信はDNS失敗、連携経由での保存を試みる。
