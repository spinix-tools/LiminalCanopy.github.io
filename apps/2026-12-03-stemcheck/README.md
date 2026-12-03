# StemCheck — 同期ループ検品
2026-12-03 / MVP v1.0

## ターゲット・選定理由
ゲーム作曲家、サウンドデザイナー、小規模ゲーム制作チーム。同期して繰り返すステムの納品時、1フレームの違いも反復で累積する。国内の [ロジカルビート](https://logicalbeat.co.jp/blog/11023/) は WAV の smpl によるループ設定を解説し、[MusMus](https://musmus.main.jp/app/bgm-loop-maker/) はループ編集を提供。海外の [Layered Loops](https://edu.maximegoulet.com/en/layered-loops/) は同一長の素材を要件とし、[FMOD](https://www.fmod.com/docs/2.04/studio/managing-assets.html) は継ぎ目のクリックに注意を促す。関連競合 [CARVE](https://raito.studio/carve/)・[AutoLooper](https://github.com/YoshimiKudo/AutoLooper) はループ編集/検出。実需要・市場規模・課金意向は未検証。

## 差別化仮説
単曲のループ探索でなく、複数 WAV の同期条件と継ぎ目段差を同時に検品。先頭の有効ファイルに対する開始フレーム・長さ・サンプルレート、反復時の区間長由来の累積ずれ、各チャンネルの最大段差を別々に報告。入力音声は改変せず JSON を出力。競合の同等機能の不存在は未確認。独立したアンビエントループは対象外。

## 起動・仕様
index.html をブラウザで開く。合成デモまたは WAV 2〜12本（合計128 MiB以下）。RIFF PCM 16/24 bit、1/2ch、8〜192kHz。smplモードは無限順方向・整数位置の単一ループのみ。smpl の包括終点を排他的終点に変換（[WAVRef](https://wavref.til.cafe/chunk/smpl/)）。全体モードは smpl を使用しない。閾値はユーザー設定の %FS で聴感品質の判定ではない。デモは2/3一致、段差警告1、1フレーム短い素材は100周で -12.5ms。データの送信・収集・追加有料APIなし。

## テスト
`node test.cjs`：200生成ケース、異常RIFF、区間境界、設定、全体モード、独立PCM24ステレオ/奇数チャンク標本に合格。
`python test_browser.py`：Chromium（Playwright、/usr/bin/chromium）、デモ、モード変更、実WAV選択、不正ファイル、JSONダウンロード、390px幅、JS例外・HTTP通信0件に合格。HTMLをset_contentで読み込み、file URL自体は未検証。

## 制限
PCM拡張形式・float・圧縮WAV・RF64・複数ループは対象外。音声の拍や位相、無音区間、聴感、ゲームエンジンでのメタデータ解釈、他ブラウザ、上限容量は未検証。既存の会話内アプリと機能比較し、stem/loop/WAV コミット検索では該当なし。apps一覧取得は非対応のため全件照合未実施。
