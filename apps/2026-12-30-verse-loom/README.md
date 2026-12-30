# Verse Loom — 歌詞の譜割り比較
2026-12-30 / MVP v1.0。index.html をブラウザで開く。登録・依存・通信・録音なし。

## 対象・市場・差別化仮説
作詞作曲家、歌声合成ユーザー、同一旋律に複数節を付ける編曲者・音楽教員。日本ではCASIO Lyric Creatorが音節分割・譜割り、Synthesizer Vが歌詞一括入力を提供。海外のMuseScoreも音節入力とメリスマを扱う。既存機能を補完し、節ごとに異なる譜割りと共通譜割りの時間不足を比較する独立ツールを狙う。直接需要・売上・教育効果・競合全機能は未検証。
- https://www.casio.com/jp/electronic-musical-instruments/brands/casiotone/vocalsynthesis/
- https://sv1.docs.dreamtonics.com/ja/synthv/basic-usage/pianoroll
- https://handbook.musescore.org/text/lyrics

## 操作・モデル
音符長は1〜32の整数単位、歌詞は空白区切りの自作音節ラベル:最低長（1〜256）。| でフレーズを区切る。各節最大12フレーズ、各80音符・音節、1音節につき連続1〜8音符（指定上限）。全音符・全音節を順番通り使い切る。共通割当は両節で音節数と音符境界を一致させる。動的計画法で不足単位の総和、次に最低長を超えた長さの二乗和を最小化する。同点は探索順。独立割当と共通割当の不足差、割当不能、音節別不足を表示。JSON出力。サンプルは独立0、共通3単位不足。歌唱の自然さ、語アクセント、発音、タイ、休符、音高、音節自動分割、楽譜入出力は対象外。最低長は利用者の仮定であり医学的・音声学的閾値ではない。

## 検証・重複
node test.cjs：300生成条件×3割当方式の独立全列挙比較900件、固定・異常条件6件に合格。python browser_test.py：ChromiumのHTML直接読み込みで初期例、JSON実ダウンロード、旧結果無効化、割当不能、不正入力、リセット、390px幅、JS例外・HTTP要求0件を確認。実歌唱・他ブラウザ・最大負荷は未検証。テストにはNode.js、Python PlaywrightとChromiumが必要（アプリには不要）。
専用ブランチ870項目名と関連README9件を確認。RangeAccordに近い移調案は棄却。MoraSeamは短歌等の音数境界、AccentTailは日本語アクセント教材、Breath Weaveは交代ブレス、Contour Transferは移調耳トレ。本作は複数節の音符割当比較。全ソース比較は未実施。保護楽曲・録音なし、個人情報・秘密情報の収集・外部送信・永続保存なし、課金APIなし。
