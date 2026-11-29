# LoopPort — WAVループ移植・監査
2026-11-29 / MVP / 日本語UI / 静的HTML

## 対象・選定理由
ゲーム音響制作者、サンプラー素材制作者、DAWから別環境へWAVを納品する人。サンプルレート変換後、smplループの消失や旧フレーム番号の残存を修正する用途。国内の需要の手掛かりは[UniWaveLoop](https://github.com/kraihd/UniWaveLoop)と[QiitaのUnity実装記事（2025-03-17）](https://qiita.com/ELIXIR/items/e169d9c31d09cff2bfdc)。海外では[LoopAuditioneer](https://github.com/GrandOrgue/LoopAuditioneer)と[Wavosaur](https://www.wavosaur.com/quick-help/loop-points-edition.php)がループ編集を提供し、[AutoLooper](https://github.com/YoshimiKudo/AutoLooper)も複数形式を扱う。市場規模、検索量、支払意思は未検証。

## 差別化仮説
ループ検出・音声編集ではなく、変換前後の2ファイルの比較と修復に集中。元の開始・排他的終了境界を別々に有理数で最近接丸めし、smplの包含終端へ戻す。変換先の音声・smpl以外のチャンクはバイト単位で維持する。全長差、丸め誤差、旧ループを可視化する。根拠：[WAVRef smpl](https://wavref.til.cafe/chunk/smpl/)。競合に同等機能がないことは未確認。直近の制作履歴とGitHubのloop/smpl/wav/audioコミット検索で直接の重複なし。全既存コードの確認は未実施。

## 使い方
index.htmlをブラウザで開く（または静的配信）。合成デモは44.1→48kHz、4410–13229→4800–14399（包含終端）、0.1–0.3秒。実ファイルは元のsmpl付きWAVと変換済みWAVを選び、先頭追加・削除がある場合のみ変換先フレーム単位のオフセットを指定する。WAVまたは監査JSONを保存できる。

## 制限
通常のRIFF PCM 8/16/24/32bit、1–8ch、8–192kHz、各32MiB、単一の整数前方ループのみ。RF64、WAVE_FORMAT_EXTENSIBLE、複数ループ、分数、圧縮音声は非対応。元smplをコピーし、レート・境界を更新し、SMPTEとループcue IDを0にする。変換先smplは置換、その他のチャンクは保存するが参照整合性は未検査。音声そのものの変換、波形一致、実機ループ、音の継ぎ目、変換前後の同一性は検証しない。入力を外部送信せず、外部APIや有料サービスを使用しない。

## テスト（実行済み）
- `node test.cjs`：固定検査合格。BigInt基準の乱数400/400（有効395、丸めで長さゼロ5件を拒否）。PCMデータ一致、smpl追加/置換、奇数チャンクのパディング維持、不正入力拒否。
- `python test_browser.py`：Chromiumで合格。ファイル入力、WAV/JSONダウンロード、オフセット、エラー時出力無効化、デモ復帰、390px幅、JS例外・HTTP要求0件。環境のfile://制限により同一HTMLをset_contentで実行。実ファイル互換性は未検証。
