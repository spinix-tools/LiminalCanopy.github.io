# Pick Atlas — 弦移動の完全練習 / 2027-01-01

対象: ギターのオルタネイトピッキングを練習する中級者・講師。弦移動の方向と出発ストロークの組み合わせを網羅する短い自作練習を生成する。

市場・差別化仮説（2027-01-01確認）: 国内ではギター・マガジン（https://guitarmagazine.jp/playing/2022-0817-hayabiki-summer-02/）とTHE POCKET（https://thepocketguitar.com/archives/11699）が弦移動・イン/アウト練習を解説。海外ではTunefox（https://www.tunefox.com/guitar/string-crossing-exercises/inside-picking/）、Gibson App（https://www.gibson.app/play/guides/alternate-picking-exercises）、Fabbe（https://mackan.eu/fabbe/en/train/）が関連練習を提供。固定練習や一般的な生成器を補い、指定した物理弦・移動距離に対し、出発ストローク別の全移動を重複なしで網羅し、必要な閉ループ数とカバレッジを提示する。講師の練習課題作成・検索流入を想定。需要規模、支払意思、競合全機能の網羅、教育効果は未確認。

使い方: index.htmlをブラウザで開く。弦・最大移動幅・BPM・細分・反復回数を選択し、ループを試聴、TABを保存。登録・録音・アップロード・外部通信・依存ライブラリなし。標準チューニング・開放弦の合成音のみ。

方式: 状態は(弦, D/U)。許可された異なる弦への移動でD/Uを反転する。各辺の逆辺も存在するため各非孤立連結成分はオイラー閉路を持つ。各成分でHierholzer法を適用。ループ末尾から先頭を含め、各対象辺を厳密に1回通る。同一弦連打や範囲外移動を許さない条件で、必要閉ループ数も最小。孤立弦は対象外。実際のピック軌道、手の負荷、速度、演奏精度は測定しない。最短は移動回数のみで、演奏難度の最適化ではない。

検証: `node test.cjs` — 全弦部分集合×移動幅の320条件、3520辺、固定・異常7検査に合格。`python browser-test.py` — Chromium/Playwrightで初期表示、36辺の再生成、試聴・停止、TABダウンロード、空状態、390px幅、JS例外・HTTP通信ゼロを確認。file://は環境の管理ポリシーで拒否されたためHTML直接読み込みで検証。実聴、実ギター、他ブラウザ、教育効果は未検証。

重複監査: 専用ブランチの928項目名と関連README 5件を確認。Anchor Stringsは和音間の開放弦維持であり、本作は弦移動の網羅練習。全ソース比較は未実施。
