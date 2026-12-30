# CC Overlap — MIDI割当監査
2026-12-30 / MVP v1.0。index.html をブラウザで開く。外部依存・登録・通信なし。

## 対象・市場・選定理由
ライブ鍵盤奏者、DJ、DTM制作者、MIDIコントローラーを複数使う人。国内向けAbleton・Arturiaの資料は手動割当やMIDIチャンネル競合を説明する。海外ではAbletonの割当一覧、Bome MIDI Translator Proのルーティング・ルール設定（メーカー表示79 EUR）、OBEDIAの競合対策記事がある。問題の実在と隣接有料市場の傍証だが、国内外の利用者数・市場規模・支払意思は未検証。
- 日本語圏: https://help.ableton.com/hc/ja/articles/360000038859 ; https://support.arturia.com/hc/ja/articles/19499946683932
- 海外: https://www.ableton.com/en/manual/midi-and-key-remote-control/ ; https://www.bome.com/products/miditranslator ; https://obedia.com/midi-controller-mapping-workflow/

## 差別化仮説・操作
割当の作成や実機制御ではなく、期待するtarget集合に対し不足・余分・同一targetの二重発火を検査する。意図的な複数target連動は合格できる。テストしていない入力も含め、2割当が重なる条件と具体的な入力例を全ペアで示す。DAW非依存の事前検査から検索流入を狙う。競合全機能の調査・独占性は未検証。
割当とテストを各1〜100行、scene,port,ch,cc,targetのカンマ区切りで入力。割当のみscene/port/chに*を許す。ch 1〜16、CC 0〜127。期待targetは|区切り、なしは-。一致した全割当を数え、期待する各targetに1件ずつ、それ以外0件で合格。全ペアの条件積を調べ、両方が*なら仮のScene/Port名またはch1を例示。初期例は3/6合格、重複可能5ペア。JSON出力可。合成した割当のみを同梱。

## 検証・制約
node test.cjs：200生成ケースの有限入力全列挙との比較、固定・異常・上限条件を含む17,786アサーション合格。python test_browser.py：Chromium/PlaywrightのHTML直接読み込みで初期表示、編集、リセット、旧結果無効化、不正入力、JSON実ダウンロード、390px幅、JS例外・外部HTTP要求0を確認。実機・他ブラウザ・file://直接遷移・最大表の描画負荷は未検証。テストのみNode.jsとPython Playwright/Chromiumを要する。
全一致割当が独立発火するモデル。DAW固有の優先順位、メッセージ消費、値域条件、相対CC、フィードバック、MIDI 2.0、実際の音響効果は扱わない。重複可能ペアは欠陥件数ではない。実機接続やMIDI入出力なし。楽曲・録音の使用、個人情報収集、追加API課金なし。
重複監査: 専用ブランチ868項目名と関連README9件を確認。VoiceFenceは発音ノートの時間重複、MIDI CutStateは切出し境界、Switch Bridgeはノート型奏法切替。本作はCC割当の条件重複と期待動作の照合。全コードの網羅比較は未実施。
