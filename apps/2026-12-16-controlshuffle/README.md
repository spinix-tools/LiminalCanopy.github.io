# ControlShuffle / オリエンテーリング番号監査
2026-12-16 · v1.0 · 単独HTML、無料、オフライン

## 対象と選定理由
大会コース設定者、大学・地域クラブ、練習会主催者。国内では[全日本選手権2025（10月4〜5日）](https://www.orienteering.or.jp/joc/2025/)や[常設コース一覧](https://www.orienteering.or.jp/pc/netprint/list.php)が活動基盤を示す。海外の[Scottish Orienteering Association実務ガイド p.14](https://www.britishorienteering.org.uk/images/uploaded/downloads/officials_handbook_orienteeringcourseplanning_practicalguidance.pdf#page=14)は既存器具の番号を利用し、近接・連続箇所の混同しやすい番号を避けるよう勧める。競合は無料の[Purple Pen](https://www.purple-pen.org/)（日本語対応、地図・コース作成）と[Condes](https://condes.net/)（2026-12-09に11.1公開、[番号変更・一覧](https://www.condes.net/onlinehelp/ControlMenuCommands.html)）。専用の交換案と残存リスクを示す補助ツールとして差別化を仮説化。競合の全機能調査、利用人数・支払意思・実需要の検証は未実施。

## 操作・モデル
index.htmlを開き、地点ID・平面座標・現在番号・固定フラグと各コースのID列、近接距離を入力。最大30地点・30コース（各100通過）。同じ桁数で1桁差または隣接桁の転置を類似と定義。近接・連続を各1点、双方なら2点。全番号の集合と固定地点を保つ2地点交換の最良改善を最大30回反復。局所探索であり大域最適を保証しない。初期例は5→1点。前後の候補・配置図・JSON出力を提供。公式規則判定、上下反転・書体依存の誤読、地形・実距離、IOF XML連携、現場適合性は対象外。入力はブラウザ内処理、通信・個人情報収集・API課金なし。

## テスト（実行済み）
- `node test.cjs`：独立した置換・転置照合938,961組、ランダム200配置の非悪化・固定・集合・停止条件、異常入力5件、初期例合格。初回は例の期待値を訂正。
- `python test_browser.py`：Chromium/PlaywrightでHTML直接ロード、入力更新による結果無効化、不正ID、初期化、JSON実ダウンロード、390px横溢れなし、JS例外・外部HTTP要求0件。実大会・他ブラウザ未検証。
- 重複：専用ブランチ718項目名、orienteeringコミット検索0件、RallyWitness README（卓球）を確認。全ソースの意味比較は未実施。
