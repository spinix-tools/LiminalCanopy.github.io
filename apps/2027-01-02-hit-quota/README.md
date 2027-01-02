# Hit Quota — 確率リズム設計
2027-01-02 / MVP v1.0。index.html をブラウザで開く。登録・外部通信・依存ライブラリなし。

## 対象・市場・差別化仮説
DTM制作者、ビートメイカー、電子音楽の授業。日本のKORG SQ-64にはランダム/ストカスティックモードがあり、国内akiMusicにも発音確率の解説がある。海外のAbleton Live 11は独立したノート発音率を、Novation Circuit Tracksはステップ確率を提供する。米国App Storeのsqsl Lotteryは19.99ドル掲載（2027-01-02確認）。需要の定性的な傍証で、販売数・支払意思は未調査。本作は独立抽選を指定発音数で条件付け、密度を固定した変奏を直接生成し、条件付けによる各ステップの確率変化も明示する。競合の全機能・独占性は未検証。
- 日本: https://www.korg.com/jp/products/dj/sq_64/ ; https://akim.fun/ableton-live-movie/live11/279randomize/
- 海外: https://help.ableton.com/hc/en-us/articles/360019144299-Note-and-Velocity-Chance-in-Live-11-FAQ ; https://userguides.novationmusic.com/hc/en-gb/articles/26207128061458-Using-Circuit-Tracks-Synths-MIDI-Tracks-and-Drums ; https://apps.apple.com/us/app/sqsl-lottery/id6478176905

## 操作・モデル
1〜32個の整数パーセント、固定発音数、40〜240 BPMを入力。独立ベルヌーイの発音数分布と、指定数Kで条件付けた周辺確率を前方・後方DPで算出。後方確率を用いて条件付き抽選し、独立版と固定数版を各4周生成。再抽選、合成クリック試聴、各版のMIDI（SMF0、480 PPQN、GM ch10 note42、固定velocity90）、確率CSVを保存。既定例は独立平均8.10、8発音となる確率24.76%、固定版は毎周8音。元の個別確率の維持は保証しない。確率0/100%は厳守。不可能条件は生成不可。1周は入力数×16分音符。音楽的価値、複数トラック、機種固有の確率相関・DAWでの再抽選は対象外。保護楽曲・録音・個人情報・課金なし。

## 検証・重複
node test.cjs：200生成条件を全列挙と照合、各成立条件20抽選の発音数と0/100%制約、異常5件、固定抽選、MIDIバイト列を検査し合格。python browser_test.py：システムChromiumでHTML直接注入、再抽選、MIDI/CSV実ダウンロード、音声開始・停止、不成立・異常入力、初期化、390px幅、JS例外・外部HTTPなしを確認。実聴・実DAW・他ブラウザ・商業需要は未検証。専用ブランチ941名称と関連README6件を確認。Accent Fenceはベロシティ差の乱数保護、Layer Guardはサンプル層保護、Beat Budgetはうなり。全コード比較なし。
