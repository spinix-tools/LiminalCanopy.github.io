# GrainAllowance — 木材伸縮の余裕チェック
2026-12-03 / v1.0 / single-file HTML, offline, no dependencies.

## 対象・選定理由
家具DIY、木工教室、小規模家具工房。含水率による無垢材の幅変化は国内でも実務課題（[オカムラ](https://www.okamura.co.jp/office/special_site/product/japanese_wood_furniture/woodworking/)、[マルホン](https://www.mokuzai.com/LearningWood/in_di-39)）。海外・日本語対応の既存計算機には [Woodshopmath](https://www.woodshopmath.com/tools/wood-movement-calculator)、[Art of Wood](https://artofwoodworks.com/wood-movement-calculator/)、[Woodworkcalculator](https://woodworkcalculator.com/wood-movement-calculator/)、[Mega Calculator](https://www.mega-calculator.com/ja/construction/wood-movement/) がある。総伸縮・端部や金具の余裕の計算は既に競合がある。差別化仮説は、複数の位置ごとに非対称な左右可動量を入力し、固定基準位置の成立区間を逆算すること。成立不能なら最大不足を最小化する。実需・検索量・収益性は未検証。

## 使用方法とモデル
index.html をブラウザで開く。板幅・施工時/乾燥時/湿潤時の含水率（6〜14%）・寸法変化係数上限（%/含水率1ポイント）・基準位置の制約・最大100個の可動位置と左右の実可動量を入力。係数は材に応じて利用者が設定し、初期値は架空例。位置 x、基準 a、係数 c、含水率差 Δm に対する変位は (x−a)×c/100×Δm。端点条件を区間に変換し、共通部分を求める。成立不能時は全左右可動量への同一加算量を64回二分探索し、最大不足を近似最小化。結果は図・表・JSON・印刷で確認可能。丸め表示に注意。

## 検証
`node test.cjs`: 独立したアフィン上包絡の交点全探索300例、固定5例、不正入力14例に合格。`python test_browser.py`: Chromiumで同一HTMLの読み込み（file URLは管理制限で拒否）、成立/不能、JSONダウンロード、入力無効化、不正入力、リセット、390px幅、JS例外/外部HTTP要求ゼロを確認。サンプルは現在基準400mmの最大不足0.8mm、成立範囲533.333〜566.667mm、提案533.333mm（丸め）。

## 境界・重複
単一基準・一次元・一様な自由伸縮モデル。実材・反り・摩擦・拘束・複数固定点・荷重・加工公差・金具の強度は未検証。構造安全の判定には使用しない。個人情報収集・外部通信・有料APIなし。専用ブランチの398ディレクトリ名と wood movement / moisture / grain allowance / 木材 伸縮 のコミット検索を確認し直接重複は未発見（全ソースの比較は未実施）。
