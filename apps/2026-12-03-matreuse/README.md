# MatReuse — 額縁の再利用計画 / Frame inventory matcher
2026-12-03 · MVP · Offline, no dependencies

## 対象と選定理由
写真展・小規模ギャラリー・写真クラブ・個人作家。既存額の再利用で購入数を抑えたいが、複数作品の寸法とマットの余白を同時に合わせるのは面倒。日本では額縁のタカハシが任意寸法のマット注文とシミュレーターを提供し、アトリエフォロンも窓寸法・余白の指定を案内。海外の Frame Today は展示費用を抑える規格額の使用を推奨。FramingMath と FramingLab は主に個別の寸法計算を提供する。調査範囲での差別化仮説は、手持ちの実物額を使った一括割当・購入必要数の最小化・可視余白の偏差最小化。需要量、競合の全機能、支払意思、独占性は未検証。
- https://www.gakubuti.net/product/mat
- https://www.folon.jp/item/額装用マット/
- https://www.frametoday.com.au/picture-framing-news/exhibition-framing-guide-for-artists
- https://framingmath.com/
- https://framinglab.tools/mat-board-calculator

## 使用法・モデル
index.html をブラウザで開く。作品・額を各12件まで ID,幅,高さ（整数mm）で入力。額の実測内寸、片側見切り、作品へのかぶせ、最低可視余白、目標余白、下辺の追加余白を指定。作品の向きは固定、額のみ90度回転可。物理的に作品が収まり、四辺の最低余白を満たす組のみ適合。ビットマスクDPで割当数最大、同数なら四辺の目標余白からの絶対偏差合計最小。余白は0.5mm刻み。新規額の購入必要数は全作品を1額ずつ同時展示する前提。模式図・窓寸法と位置・未割当理由・JSON・印刷を提供。画像や個人情報の収集、通信、外部APIなし。

## 検証
- `node test.cjs`: 独立再帰全探索250/250、不正入力6件、位置ずれ境界、12×12回転ケース合格。
- `python test_browser.py`: Chromium同一HTML操作、初期値3/4・偏差70mm、JSON実ダウンロード、旧結果無効化、配置不能、不正入力、リセット、入力HTML非実行、390px横溢れなし、JS例外・HTTP要求0件。file URLは環境の管理制限で拒否されたためset_contentで検証。
- 実際の額装、印刷出力、材質・厚み・深さ・公差・固定強度、収益性は未検証。注文や裁断前に実測と業者確認が必要。
- 重複調査: 会話内既存案と比較、GitHubコミット検索 mat board/framing/frame reuse/額装 は該当なし。appsディレクトリ取得は非対応のため全件照合なし。
