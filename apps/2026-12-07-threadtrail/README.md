# ThreadTrail / 刺し順の下書き
2026-12-07 · MVP · index.html をブラウザで開く。依存ライブラリ・通信・登録なし。

## 対象と市場
刺し子・線刺繍の図案制作者、教室、愛好家。国内のオリムパスは長い直線を連続して刺すこと、糸始末を解説。日本向けSashikoは有料図案と運針アニメーションを提供。海外SashiPathは図案・実寸印刷・進捗・有料設計機能を提供。Sashiko Pattern Libraryにも経路・刺し順機能がある。関連需要の兆候だが売上・利用者数・支払意思は未確認。
- https://www.olympus-thread.com/basic/sashiko/20/
- https://apps.apple.com/jp/app/sashiko-%E5%88%BA%E3%81%97%E5%AD%90/id6822316268
- https://apps.apple.com/us/app/sashipath-sashiko-patterns/id6819082987
- https://sashikolib.org/

## 差別化仮説・操作
任意の6×6格子（60辺）をクリックで編集し、線を重複せず、指定線以外を通らない連続経路の最少本数と具体的な順序を計算。直進限定の場合の本数を併記。経路別表示・JSON出力。各非空連結成分の奇数次数頂点数を o とすると最少本数は max(1,o/2)。仮想頂点を奇点につなぎ、オイラー閉路を求め、仮想頂点で分割する。初期例は30辺、直進6本、自由折れ曲がり2本。数学的下限と実現経路を同時提示することが差別化仮説。競合の最適化アルゴリズムは未検証。物理的な運針・表裏・交点での針目・糸長・糸始末は扱わず、実際の作業削減を保証しない。

## 検証
`node test.cjs`: 3×3格子の4096部分グラフ全列挙、6×6の乱数500例、不正入力2例合格。全辺の一回使用・連続性・独立Union-Findでの下限・直進本数を照合。`python test_browser.py` (Playwright / Chromium): 編集、経路切替、JSONダウンロード、390px幅、JSエラー・HTTP要求ゼロを確認。file URLは環境制限で拒否されたためHTML直接読み込みで検証。実際の刺し子・他ブラウザ・支払意思は未検証。既存GitHubコミットの sashiko / 刺し子 / Euler / embroidery 検索は0件。全ディレクトリ・全ソース比較は未実施。
