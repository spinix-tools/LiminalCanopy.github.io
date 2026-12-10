# MusetteCheck / うなり測定監査
2026-12-10 · MVP v1.0 · index.htmlをブラウザで開く。登録、API、依存ライブラリ、録音、外部通信なし。

## 対象・市場・差別化仮説
アコーディオン調律工房、リード楽器の修理学習者。国内monte accordionは2023–2025年の全体調律280件を公表（同店自己報告）。TOKYOベイアコは複数リードのうなり設計を解説。海外Accordion Tuner、SmeggTuner、Dirk's Tunerには複数リード・うなりの計測機能がある。直接計測の代替ではなく、既存の測定記録から成立する音高順と次に測るペアの予測範囲を求める独立検算ツール。市場規模・利用意向・競合全機能は未検証。
- https://www.ne.jp/asahi/monte/accordion/repair.htm
- https://act-bay.com/tuning
- https://github.com/dan-vine/accordion-tuner
- https://smeggtuner.com/docs/
- https://www.accordions.com/index/art/art/tuning_en.shtml

## 操作とモデル
A/B/Cの絶対周波数範囲とAB/AC/BCのうなり範囲をHzで入力。未測定のペアは両欄空白。小数3桁まで、正の絶対周波数、上限10000Hz。全6音高順を列挙し、差分制約のFloyd–Warshall閉包で矛盾、各音高の厳密な上下限、同時成立例、各うなりの範囲の和集合を求める。整数mHz計算。初期例A=440、AB=2、AC=3なら4音高順、BCは1または5Hz。BC=2なら矛盾、BC=1なら2音高順。同音は順序が重複し、個別上下限は自由に組み合わせられない。JSON保存・印刷表示対応。測定値の真偽、倍音・振幅、風圧による変化、物理的な調律方法は対象外。数値は架空例。

## 検証
- node test.cjs: 600生成ケースで小整数の独立全探索と音高順・上下限・うなり範囲・成立例を照合、固定6検査、合格。
- python test_browser.py: Chromium/PlaywrightのHTML直接読み込み、初期例、矛盾、絞り込み、JSON実保存、旧結果無効化、不正入力、リセット、390px幅、JS例外・HTTP要求0件、合格。
- 実楽器、通常のfile URL起動、他ブラウザ、印刷実行は未検証。
- 重複: 専用ブランチappsの579項目名と5語コミット検索、ReedReserve/BeatBridge/MeshBeat/ReedGapのREADMEを確認。明白な重複なし。全ソースの網羅比較は未実施。
