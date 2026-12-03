# ClayPair / 焼成後の嵌合設計
2026-12-04 / MVP / 日本語 / 外部依存なし

## 対象・選定理由
陶芸作家、教室、蓋物を作る趣味層。器と蓋の焼成後寸法が合わず作り直す課題を、試験片の測定値から事前検討する。国内の陶芸手帖は工程記録、CalculatorBoxは収縮率と寸法逆算を提供。海外ではClayFitが測定値の平均・ばらつき、Kilnshrink（日本ストア600円）が観測範囲を扱う。需要の傍証であり、売上や利用者数の検証ではない。
- https://www.tougeitecho.jp/
- https://calculatorbox.org/ja/t/clay-shrinkage-calculator/
- https://apps.apple.com/us/app/clayfit-clay-shrinkage/id6797350247
- https://apps.apple.com/jp/app/kilnshrink-clay-shrinkage/id6777078165?platform=ipad

## 差別化仮説・使い方
単一の収縮率逆算ではなく、器と蓋の観測保持率を独立に全組合せし、指定直径差を守れる蓋寸法を探す。index.htmlをブラウザで開き、各行に成形時,焼成後のmm値を入力。器の成形時内径と許容直径差、蓋の刻みを指定して計算。最大100試験片/側、蓋は刻みの正の整数倍かつ1000mm以下。最悪側の余裕を最大化（同点は小寸法優先）、成立数と連続寸法の理論範囲を表示。不成立の場合も最悪違反を最小にした参考案を明記。JSON出力・印刷対応。外部通信・登録なし。
保持率の最小/最大を aMin,aMax,bMin,bMax、器の成形内径を D、蓋の成形外径を L とすると、直径差の範囲は [D*aMin-L*bMax,D*aMax-L*bMin]。連続範囲は1000mm上限適用前。許容境界の浮動小数許容誤差は1e-9mm。

## 検証
`node test.cjs`：全組合せを直接計算する独立検証300ケース一致、無効入力12件拒否、100試験片と0.1mm刻みの境界、成立/不成立例合格。初期例は器100mm、許容1〜5.5mm、蓋95mm、直径差1.45〜5.35mm、成立2候補。
`python test_browser.py`（Playwright、/usr/bin/chromium）：HTML直接読み込み、条件変更と旧結果無効化、不成立、無効入力、リセット、JSONダウンロード、390px幅、JS例外・外部HTTP要求0件。file URLは環境の管理制限で拒否されたためset_contentで検証。

## 制限
観測範囲は将来の保証や統計的信頼区間ではない。独立組合せは同一窯内の相関を無視し保守的な場合がある。反り・真円度・釉薬厚・測定誤差・膨張・実物の嵌合、印刷実物、他ブラウザ、英語UI、市場規模・収益性は未検証/対象外。競合の機能独占は主張しない。既存コミットのpottery/shrinkage/ceramic/陶芸検索では該当なし、apps一覧はディレクトリ取得非対応のため網羅比較未実施。
