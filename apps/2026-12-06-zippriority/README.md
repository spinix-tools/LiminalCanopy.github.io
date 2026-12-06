# ZipPriority / ZIP重ね順設計 v1.0
2026-12-06｜2〜6個のZIPを同じフォルダへ順に展開する前の、希望提供元と上書き順序の検証ツール。単体HTML、通信・登録・外部依存なし。

## 対象と選定理由
ゲーム用MOD・素材パックの利用者、制作会社の差分素材納品、複数の更新パックを扱う担当者。国内にはZIPの比較・文字化け対策、海外にはMOD競合の表示・順序管理や書庫比較の市場がある。市場規模・検索数・支払意思は未測定。

## 競合と差別化仮説（2026-12-06調査）
- 国内：ZIP差分チェッカー（CRC32とサイズで2書庫を比較） https://kawauso-tools.com/zipdiff/
- 国内：ZipScope（文字化け対策・閲覧、アプリ内購入） https://macsoft.jp/zipscope/
- 海外：BSA Conflict Viewer（MO2用の提供元・上書きチェーン表示） https://github.com/wallhead/BSA-Conflict-viewer
- 海外：ToolsFYI（ZIPの単体パス衝突監査・2書庫差分） https://www.toolsfyi.com/tools/developer-tools/zip-portable-path-collision-audit
- 海外：JAD Apps（2 ZIP差分、有料プラン） https://jadapps.app/archive-tools/archive-diff
- 仕様参照：Microsoftのファイル名規則 https://learn.microsoft.com/en-gb/windows/win32/fileio/naming-a-file
- 文字コード参照： https://www.conbu.jp/tool/filename-limits/zip.html
差分表示や競合検出そのものではなく、重複パスごとに残したい提供元を選んで、全希望を満たす**パッケージ単位の順序が存在するか**を計算する。既存製品に同等機能がないことは未証明。既存481件のapps名と関連コミット検索で直接の重複は確認されなかった。RenameRelayは改名順の問題であり、本作の展開順とは異なる。全ソースの比較は未実施。

## 使い方と制約
index.htmlをブラウザで開く。サンプルまたはZIPを2〜6個選択し、重複パスごとに希望提供元を選ぶ。現在順を上下ボタンで編集、成立時は候補順を適用し、JSONを保存できる。JSONには入力ファイル名・パスが含まれるので共有前に確認する。実ファイルへの操作なし。
後勝ち・同一ルート・空の展開先を仮定。最大6!通りを列挙し、未達希望数、現在順との逆転ペア数を辞書式最小化する。未達が残る候補は自動適用不可。パス比較は完全一致またはNFC＋小文字化の近似。書庫内重複とファイル対フォルダ衝突は別の構造的問題として判定を保留する。
通常の単一ディスクZIPのみ、各32 MiB・2,000項目・パス4096バイト・64階層まで。ASCIIまたはUTF-8フラグ付き名。ZIP64、分割、暗号化、特殊ファイル、非ASCII旧来コードは対象外。中央ディレクトリのみを読み、ペイロード・ローカルヘッダ・CRC実測・実環境の上書きや権限・既存ファイル・OS完全互換は未検査。ZIPの安全性を保証しない。

## テスト（実施済み）
- `node test.cjs`：固定10アサーション、独立列挙とのランダム比較500/500（2〜4パック）、6パック反転例。追加引数でPython生成ZIP1件の解析と切断拒否を確認。
- `python test_browser.py`：システムChromium＋PlaywrightでHTML直接読込。サンプルの成立・循環矛盾、適用、実ZIP2件の読み込み、JSON実ダウンロード、破損ZIP拒否、リセット、390px幅、JS例外・HTTP要求0件を確認。
- 実解凍・他ブラウザ・最大項目数での性能・実ユーザー調査は未検証。
