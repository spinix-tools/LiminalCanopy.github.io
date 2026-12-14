# PressureBridge / 筆圧カーブ比較
2026-12-15 · v1.0。index.htmlをブラウザで開く。依存ライブラリ・登録・外部通信・有料APIなし。

## 市場・選定理由
対象：デジタルイラスト制作者、ペンタブレット利用者、講師。国内のCLIP STUDIO PAINTとWacomには筆圧調節機能があり、海外にも筆圧テストや設定機能がある。設定変更の再現性を検討する補助ツールとして検索流入を狙う。
- 国内：CLIP STUDIO https://support.clip-studio.com/ja-jp/faq/articles/20190228 ／ Wacom https://101.wacom.com/UserHelp/ja/Pen_Con_Full.htm
- 海外：Krita https://docs.krita.org/en/reference_manual/preferences/tablet_settings.html ／ TestMyKit https://testmykit.app/pen-pressure-test/ ／ Sunnysidesoft https://www.sunnysidesoft.com/ja/stylus-pen-pressure-tilt-twist-test/
- 差別化仮説：選定Aの3強度の中央値から単調な折線を作り、Bの別試行で目標誤差の改善・悪化を計算。既存の設定機能を置き換えず併用。直接需要・市場規模・支払意思・独占性は未検証。次は作画者5人で採取負担と設定への転記可能性を確認する。
- 重複確認：専用ブランチ691項目名、筆圧/stylus/pressure curve/PressureBridgeのコミット検索各0件。麻雀案は既存PaiStockと重複し棄却。全ソース網羅比較は未実施。

## 使用法・限界
弱20・中50・強80%の主観的な目標強度ごとにA/B各3〜30個の値を入力。受信筆圧表示はpenイベントの接触時のみ、座標や筆跡は保存しない。A中央値が厳密昇順かつ0〜100の内側なら(0,0),(弱,20),(中,50),(強,80),(100,100)を線形補間。Aの範囲重複を警告。Bの各強度の平均絶対誤差を等重み平均。Bは曲線作成に使わない。Bを見てAを調整した場合は新しいBが必要。模擬入力、JSON保存、全消去を実装。入力はページを閉じると消える。ブラウザが報告する正規化値であり物理的な力の校正ではない。ドライバ設定の自動適用、実機描画、目標強度の妥当性、統計的有意性は対象外。サンプルは架空、B誤差15.11→4.69pp。

## テスト
node test.cjs：214件合格（200組の単調性・端点・制御点、固定例、異常入力、悪化、B非干渉、範囲重複）。python test_browser.py：システムChromium/Playwrightで初期表示、スライダー、悪化、不正入力、リセット、合成pen/mouseイベント、JSON実ダウンロード、390px横溢れなしを確認。JS例外・外部HTTP要求0。Playwright同梱ブラウザが未導入のためシステムChromiumを使用しHTML直接ロード。実ペン・他ブラウザは未検証。
