# ButtonPitch v1.0 — ボタン穴の制約付き配置
2026-12-13 / 無料・オフラインMVP

## 使用方法
index.html をブラウザで開く。総目数または段数、穴数、穴幅、両端余白、穴間の最低空き、禁止範囲を入力して計算。理想・提案の図、位置表、編む順番、JSON保存を提供。総数2〜2000、穴2〜40、禁止位置は1始まりの閉区間。サンプルは開始位置7,22,42,56,77,95、最大ずれ3.8、総ずれ7、単純丸めの違反2件。

## ターゲット・市場・差別化仮説
手編み作家、編み物教室、パターン制作者。国内向けKnitBuddyとKamesan Toolsにはボタン穴の均等割付機能がある。海外のCountfolkは均等割付を提供するが、模様・ケーブル・増減等は自動考慮しないと明記。穴全幅の禁止範囲と最低空きを同時に満たし、両端を固定して最小のずれを探す機能を差別化仮説とする。実利用者数・支払意思・競合全機能は未検証。
- https://apps.apple.com/jp/app/id6816652688
- https://kamesan-tools.web.app/ja/tools/buttonhole-positions/
- https://countfolk.com/knitting-buttonhole-spacing-calculator/
- https://stitchtip.com/en/buttonhole-spacing-calculator

## 計算と制限
理想開始位置からの最大絶対ずれを最小化し、同値なら総絶対ずれを最小化。整数に拡大した誤差と2段階の動的計画法（O(穴数×総数)）で厳密に計算。両端固定・同じ穴幅・直線状の離散位置が前提。間隔の均一性自体、布の強度、伸縮、ボタン寸法、編み技法は最適化対象外。実物で確認すること。

## テスト
- `node test.cjs`: 独立全列挙1000ケース、最大規模、禁止端点、異常入力7件、パーサー合格。
- `python test_browser.py`: Chromiumでサンプル、JSON実ダウンロード、制約解除、配置不可、不正入力、再初期化、390px幅を確認。JS例外・外部HTTP要求0件。他ブラウザ・実物での試し編みは未実施。
- 既存コミットの knitting gauge / buttonhole / button spacing / ButtonPitch 検索は各0件。apps一覧取得は失敗したため全既存作品との重複照合は未完了。

外部API、ライブラリ、登録、個人情報収集、データ送信なし。
