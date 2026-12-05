# SeamShift — ポスター接合線設計 v1.0
2026-12-05 / 日本語 / 単体HTML / 登録・外部通信不要

## 対象と選定理由
学校・展示会・小規模店舗・家庭の分割ポスター印刷。国内のポスター分割印刷メーカーは重なり、余白、切り取りガイドを設定できる。海外のAcrobatやRasterbatorも同様の工程を支援し、文字や焦点を接合線から離す実務上の課題がある。需要の定性的な証拠であり、売上・利用者数・収益性は未確認。
- 国内: https://xtools.jp/tools/poster-tiler/
- 海外: https://helpx.adobe.com/uk/acrobat/desktop/print-documents/booklets-posters-banners/posters-banners.html
- 接合線回避の実務ガイド: https://speakerdeck.com/gaven666/crop-before-you-tile-a-visual-workflow-for-turning-photos-into-wall-posters

## 差別化仮説と使い方
固定等間隔の分割ではなく、保護矩形・重要度・重なり・安全幅・枚数予算を使い、整数mmの不等間隔の格子を最適化する。index.htmlをブラウザで開き、完成寸法・用紙条件・保護矩形を入力して計算。接合線マップと重なり込みの切り出し座標CSVを得る。画像や印刷PDFそのものは生成しない。競合全機能の網羅調査は未実施。

## 設計
各方向の動的計画法で、分割数ごとに重み付き接合帯干渉を最小化。同点は軸内の区間長二乗和で選択。縦横の候補を組み合わせ、枚数上限内で干渉→枚数を最小化。干渉は矩形×接合線ごとに加算し、接触も含む。重なりは半幅×2、各区間の最小幅は原則その全幅（重なり0なら1mm）。各方向最大12分割、最大100枚、完成各辺1200mm以下、保護矩形30件以下。用紙向きは幅・高さの手動交換。実プリンタの印字領域、裁断精度、印刷品質は保証しない。

## テスト
- `node test.cjs`: 400短軸の独立全列挙照合、サンプル（最少6枚・干渉8→8枚・干渉0）、タイル寸法、異常入力、1枚の場合に合格。
- `python test_browser.py`: Chromium実HTML、予算変更、古い結果の無効化、CSV保存、異常予算、リセット、390px幅、JS例外・HTTP要求0件を検証。環境のfile URL制限により同一HTMLをset_contentで読み込んだ。他ブラウザと実物印刷は未検証。
