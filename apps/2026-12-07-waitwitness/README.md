# WaitWitness / 待ち牌・フリテン監査
2026-12-07 · MVP · 学習・牌譜の事後検討向け。index.html をブラウザで開く（依存ライブラリなし）。

## 対象・選定理由・差別化仮説
日本の麻雀初心者、教室、海外リーチ麻雀学習者向け。国内には[雀天](https://janten.net/tools)や[受け入れ枚数練習](https://asayake.org/Ishanten/)、海外には[Riichi Trainer](https://github.com/Euophrys/Riichi-Trainer)や[Riichi Sensei](https://apps.apple.com/us/app/riichi-sensei-mahjong-scoring/id6747702966)がある。競争は強い。待ちの残数と全待ちのロン制限の根拠を並べ、残数ゼロの待ちも捨て牌フリテンの根拠に残す教材という差別化仮説。需要規模、利用率、支払意思、独占的機能は未検証。[ルール参考：麻雀王国](https://mj-king.net/rule/rule/2_10.html)、[RiichiKit](https://riichikit.com/ja/blog/wait-on-tiles-in-your-own-pond)。

## 機能・制限
13/14枚の門前手牌、自己の全捨て牌、重複しないその他の既知牌を入力。通常形・七対子・国士無双の全構造待ちを列挙し、捨て牌フリテン根拠、未確認枚数上限、打牌別比較を表示。作例では2s切りが1s/4s待ち（1s残数0でもフリテン）、3s切りは2s/5z待ち（捨て牌フリテンなし）。両者の未確認枚数は4枚。JSON出力。役・点数・見逃し・副露・槓・三麻・向聴数・山の実数・実戦推奨は対象外。個人情報不要、外部送信・自動保存なし。

## 検証
node test.cjs：固定9件、独立の全メンツ候補探索と生成240件照合、全合格（七対子・国士の条件式は共有）。ChromiumでHTML直接読み込み、詳細選択、JSONダウンロード、入力拒否、結果無効化、リセット、390px幅を検証。JS例外・外部HTTP要求0件。file URLは環境ポリシーで拒否。実利用・他ブラウザは未検証。既存496ディレクトリ名を確認したが全ソース比較は未実施。
