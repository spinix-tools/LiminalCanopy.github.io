# Choke Trace — ドラム排他発音の比較
2026-12-30 / MVP 1.0。index.html をブラウザで開く。外部依存・通信・登録・録音なし。

対象: ビートメイカー、ドラム音源制作者、DTM学習者。ハイハット等のチョーク設定は国内の[Sleepfreaks](https://sleepfreaks-dtm.com/ableton-live-tips/drum-rack-choke/) と [Media Integration](https://support.minet.jp/portal/ja/kb/articles/maschine-software-managing-sounds-groups-project) が解説。海外の [MASCHINE](https://docs.native-instruments.com/online-guides/maschine-mk3-manual/en/managing-sounds%2C-groups%2C-and-your-project) はSend/Receive、[XOの解説](https://www.youtube.com/watch?v=I2dwb3Xfibk) はミュートグループを扱う。隣接市場の [Drum Notes](https://play.google.com/store/apps/details?id=com.drumap.android) は調査時100K+ダウンロード。これらは需要の傍証であり、本アプリの需要・収益性は未検証。

差別化仮説: 同一パターンで2種類の排他設定を比較し、打音ごとの発音長、切断原因、次周の切断を可視化。音源の移行前・設定変更前に意図しない切断を発見する。専用ブランチのapps一覧と関連README10件を確認。Stick Relayは左右手順、Tail Ledgerは残響蓄積、Voice Tail Budgetはボイス容量、Switch Rosterは奏者配置。本作はチョーク設定による発音長比較。全ソース・競合全機能は未照合。

操作: 16ステップをクリックで編集（休符/O/C/X/K）、40〜240 BPM、4パッドの自然長10〜3000ms、A/BそれぞれOff/1S/1R/2S/2R。Sは同グループの先行音（同パッドも含む）を停止、Rは停止されるだけ。自然終了前の最初の該当Sを周期的に検索。自然終了と同時なら切断扱いしない。A/Bの発音長、原因、差、切断長合計、JSON出力、2周の合成音試聴。初期例は9打中1打の長さが変化、切断長合計A=725ms、B=2075ms。合計は各ボイスの長さの総和であり時間軸上の総無音時間ではない。

検証: node test.cjs — 300生成パターン×2設定を独立イベントシミュレーションで比較（600件）、固定7検査合格。python browser_test.py — システムChromiumにHTML直接注入、設定変更、初期化、空/不正入力、音声開始・停止、JSON実ダウンロード、390px幅、ページ例外・外部HTTP要求ゼロを確認。実聴・実音源・他ブラウザ未検証。

制約: 1ステップ1打、一定テンポ、自然長を固定、2グループ。実機のフェード・ポリフォニー・同時打・エフェクト・サンプル読み込み・MIDI非対応。試聴は合成ノイズ/正弦波、2周の発音開始のみ（仮想3周目の打音は発音せず、切断だけ反映）。小音量で試聴。実機再現ではない。保護楽曲や録音を使用しない。
