# Insert Pause Weave — 3Dプリント埋め込み停止計画
2026-12-27 / MVP / 単体HTML・通信・登録不要

## 対象・市場・差別化仮説
FDMプリントで複数のナット・磁石などを埋め込む個人メーカー、試作担当、工房。国内のRaise3D総代理店とBambu Studioの日本語記事は挿入停止の具体的用途を紹介。海外のPrusaSlicer、Curaはレイヤー指定停止を提供し、Batch Studioは異なる層の磁石では停止を繰り返すと説明。既存スライサーの前工程として、手入力の許容区間、既存停止、禁止区間から追加停止数の厳密最小化と作業表を提供する。競合全機能・実需規模・支払意思は未確認。
- 国内: https://www.raise3d.jp/news/209 ; https://bellonieta.net/how-to-pause-in-bambu-studio/
- 海外: https://help.prusa3d.com/article/insert-pause-or-custom-g-code-at-layer_120490?product=prusaslicer ; https://support.3ding.in/portal/en/kb/articles/cura-pause-and-play ; https://www.batchmade.studio/embed-magnets
- 重複: 専用ブランチ810項目名、関連README24件の冒頭を確認。DMX案はPatchKeep・PatchHold・PatchHandoff・CueRemapとの重複で不採用。全コードの網羅比較は未実施。

## 操作・計算モデル
index.htmlをブラウザで開く。部品ID,最早,最遅の3列を最大200行入力（いずれもレイヤー開始直前の整数番号、両端含む）。既存停止と禁止区間も指定。最大10000層。未被覆の区間を右端昇順に処理し、許容される最も右の点を追加する。最初の未被覆区間を覆う任意の最適解の点は、その右端以下の最大許可点へ交換しても、右端が同じか後の区間の被覆を失わないため最少。許可点のない部品は別記し、残りの最少計画を返す。既存停止は削除しない。初期例は5部品、既存22、追加41・62、割当不能0。図は先頭20件、表とJSONは全件。

## 検証・限界
node test.cjs: 609/609（独立全列挙600、異常入力7、初期例と最大規模2）。ChromiumのHTML直接挿入で初期計算、編集、不能検出、JSON実保存と内容照合、不正入力、リセット、390px横溢れなし、外部HTTP要求・JS例外ゼロを確認。file://は環境ポリシーで拒否。実機・他ブラウザ未検証。入力区間中の全許可位置で安全に挿入できることが前提。形状、干渉、温度、保持、機器の停止対応、G-codeは検証しない。機器への送信なし。入力は自動保存しない。実際の作業は装置の指示・スライサー表示・実物の確認を優先。
