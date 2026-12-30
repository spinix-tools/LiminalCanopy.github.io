# Beat Compass — うなりの方向判定
2026-12-31 / MVP 1.0. `index.html` をブラウザで開く。No installation, network, microphone or account.

## 対象・選定理由 / Audience & rationale
合唱・吹奏楽・弦楽器の奏者と指導者。うなりの速さ単独では周波数偏差の符号がわからない。日本のHarmonize（国内App Storeで2,459評価、調査時点）やTune Dojo、海外のInterval Recognition（Google Playで10万+ダウンロード）とBeat-Less Tuningの公開デモは音程練習の需要の間接証拠。TOKYOミュージックカラー音楽教室とSoundbrennerはうなりを使った調整を解説。
- https://apps.apple.com/jp/app/id965614965
- https://apps.apple.com/jp/app/tune-dojo/id6839524155
- https://play.google.com/store/apps/details?id=uk.co.marchantpeter.intervalrecognition
- https://www.youtube.com/watch?v=El4SwqdXyRs （説明文のみ）
- https://music-color.jp/column/sound-lab/tuning-beats.html
- https://www.soundbrenner.com/blogs/articles/hear-fix-beating-tuning-unisons-by-ear

## 差別化仮説 / Hypothesis
基準f、隠し音f+d、低・高の試験音f−sとf+sを個別に重ねる。うなりA=|d+s|、B=|d−s|。A²−B²=4ds（s>0）なのでA>Bなら高い、A<Bなら低い、同じなら一致。単独のうなり周波数の測定や任意調整ではなく、対称2試験音によるブラインド方向判定を練習する。基準3種、難度2種、試験幅3種、試聴時間3種、12問（正負各5、一致2）、両試聴後に回答、包絡線と正解、逆転誤答数、CSV。設定変更は新セッションから反映。素材はオリジナル合成正弦波だけ。

## 検証 / Tests
`node test.cjs`: 588数値条件、200生成デッキ、固定5検査、計793合格。`python browser_test.py`: システムChromium + Playwright、HTML直接注入、開始・停止、A/B完了と回答ロック、回答後グラフ、CSV実保存、次問、初期化、390px幅、JS例外と外部HTTPなしを確認。実聴・他ブラウザ・12問通し操作・学習効果は未検証。

## 重複・制約 / Limits
専用ブランチの884項目名と関連README3件を確認。Beat Caliperはcent/Hz逆算、Beat Budgetは聴取時間設計、Comma Ledgerは純正律進行最適化。本作は符号のブラインド識別。全コード・全競合機能の比較、需要規模、収益性は未検証。等振幅・同位相の正弦波を採用。周波数の直接聞き分けによる回答も排除できず、うなり単独の識別能力や聴力を測るものではない。再生完了はタイマーで管理するためバックグラウンドや中断時の実聴は保証しない。追加課金、個人情報収集なし。
