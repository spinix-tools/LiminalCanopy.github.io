# Furiten Replay / フリテン時間軸ドリル
2026-12-26 · MVP v1.0。index.html をブラウザで開く。日英併記・外部依存なし。賭け・対局・アカウント・課金・データ収集なし。

## 対象・選定理由
健康麻雀教室、初心者、海外のリーチ麻雀学習者。日本では2025-01-14のJapan Timesが世代をまたぐ普及を報道。韓国KMLの2026年発表では2025年の記録対局が9万件超（2022年の3倍超、自団体集計）。教育需要の間接指標であり、本製品の市場規模・支払意思ではない。
- 国内需要: https://www.japantimes.co.jp/news/2025/01/14/japan/society/mahjong-popularity/
- 海外需要: https://kml.or.kr/?category1=Article&lang=en&mod=document&page_id=955&uid=2378
- 国内競合: https://apps.apple.com/jp/app/id6813335044 （MhJ：ルール・待ちクイズ等）、https://mjx.jp/ （待ち牌練習等）
- 海外競合: https://riichimahjong.com/trainer （待ち・牌効率・点数・守備）

## 差別化仮説・機能
6場面16問。固定の履歴を順に追い、ロン／ツモの可否を判定、捨て牌・同巡・リーチ後の原因を個別表示。複数原因の重なり、待ち変更、役なしの見逃し、他家の鳴きによるツモ番飛ばしを対照学習。採点、前問に戻る、場面別リセット。質問は仮定であり状態を変えない。競合の全機能は未確認。まず教室で従来の単問クイズと誤答率・説明の理解を比較したい。
ルール参照: https://mj-king.net/rule/rule/2_10.html 、https://www.maru-jan.com/game/rule.html 、https://riichi.wiki/Furiten 。自分のツモ＋打牌で同巡状態を解除する簡略モデル。待ち・役の条件は所与、手牌構成・残り枚数・鳴きによる自分の手牌変化・点数・全ルールは検証しない。回答はページを閉じると消える。
重複確認: 専用ブランチの772項目名を照合し、関連READMEを確認（PaiStockは用具点検、KazoeMatrixは助数詞）。露光計画案は過去作品と重複のため棄却。全既存コードの網羅比較は未実施。

## テスト
Node.js 22: node test.cjs → 16判定・3原因チェック合格。Chromium/Playwright（390px）：全16問、誤答、戻る、リセット、横スクロールなし、JS例外なし、外部リクエストなし。python browser_test.py で再現（Playwrightと/usr/bin/chromiumが必要）。環境のfile://制限によりHTMLをset_contentで読み込み。実機Safari・教育効果・市場需要は未検証。
