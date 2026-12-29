# Contrast Seam — 曲間コントラスト監査
2026-12-30 / MVP v1.0

**対象:** 自主制作EP・アルバムの制作者、マスタリング担当者。曲順の中で設計した音量差が、曲別の再生正規化で弱まる・逆転する箇所を見つける。

**選定理由・差別化仮説:** 日本では[OTO×NOMA](https://kensukeinage.com/mastering_interval/)が曲間調整を、[Media Integration](https://www.minet.jp/contents/article/nugen-audio-koga-interview/)が配信正規化を解説。海外では[HOFA](https://hofa-plugins.de/en/shop/cd-ddp-en/cd-burn-ddp-master/)や[WaveLab](https://www.steinberg.help/r/wavelab-pro/13.0/en/wavelab/topics/audio_montage/audio_montage_cd_tool_window_r.html?contentId=Hp8Xeus30HEhddl6bcjlLg)がアルバム制作を支援。[Spotify公式](https://support.spotify.com/jp/artists/article/loudness-normalization/)はアルバム共通ゲインと曲別補正を区別する。競合するマスタリング製品と違い、測定済み数値だけで境界の差分を素早く監査する狭い用途を狙う。市場規模、直接競合の網羅、収益性は未検証。直近のSwitch Bridge、Breath Weave、Velocity Bridge、Accidental Trace、Recall Gap、Tuning Relay、Capo Counterpart、Offset Atlas、Mono Delta、Cue Stitchとは異なる用途。既存apps全一覧は取得できず全件の重複監査は未完了。

**使い方:** index.html をブラウザで開く。合成サンプルで即操作可。2〜40曲の曲名、全曲Integrated LUFS、True Peak dBTP、冒頭/末尾各3秒のLUFSをタブ区切りで貼り付け、外部で実測したアルバムLUFS、目標LUFS、ピーク上限、警告閾値を設定する。曲順は入力順。監査結果のTSV出力に対応。

**モデル:** 曲別ゲイン=min(目標−曲LUFS,ピーク上限−曲dBTP)。共通ゲイン=min(目標−実測アルバムLUFS,全曲の最小ピーク余裕)。曲間差=次曲冒頭LUFS−前曲末尾LUFS。曲別補正後はこれに両曲のゲイン差を加算。差の変化が閾値以上、または厳密な符号反転で警告する。実測・リミッター・符号化・サービス固有の処理は対象外。有限の数値のみ。原音を変更しない。合成数値のみ付属し、外部通信・音源取得・個人情報収集・有料APIなし。

**検証:** `node test.cjs` 256件合格（固定6件、乱数250件）。ピーク制約、ゲイン差の直接計算、異常値、TSV数式対策等。`python browser-test.py` Chromiumで合格（Playwrightと/usr/bin/chromiumが必要）。管理制限でfile://が拒否されたためHTML注入で検証。390px幅、TSV実ダウンロード、再計算、異常入力、リセット、外部HTTP/JS例外なしを確認。初回のブラウザテストは符号反転数の期待値が誤っていたため訂正し、反転が発生するサンプルと検算も追加。実音源、他ブラウザ、配信サービスでの聴感検証は未実施。
