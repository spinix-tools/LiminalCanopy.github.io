# Ao5 Bridge / 連続目標診断 v1.0
2026-12-21。index.html をブラウザで開く。スピードキューブの練習者・教室向け。外部依存・登録・通信・自動保存・有料APIなし。

## 需要・競合・差別化仮説
- 国内: WCA Japan Championship 2026（7月18–19日、138競技者掲載） https://www.worldcubeassociation.org/competitions/JapanChampionship2026 。競技活動の指標であり市場人口ではない。日本語のcsTimerは豊富な練習統計を提供 https://www.cstimer.net/src/?lang=ja-jp 。
- 海外: Competition Average CalculatorはAo5と目標入力を提供 https://cubeaverages.com/ 。Cube TimerはAo5・ペナルティ管理を提供 https://appandtools.com/tool/cube-timer 。既存競合が強く、機能の独占性は未確認。
- 仮説: 単一Ao5の目標計算ではなく、最古の記録が抜ける連続2窓を同時に満たすX/Yの条件付き許容上限と、通常・+2・DNF/DNSの差を独立計算する練習用の補完ツール。日本語検索と英語圏のAo5関連検索からの流入を想定。利用意向・検索量・収益性は未検証。
- 重複確認: 専用ブランチ768項目名、関連CubeWitness（手順比較）、CubeRecheck（面片入力訂正）のREADMEを確認。索引、麻雀、スリーブ案は既存作との重複を考慮し不採用。全コード照合は未実施。

## 操作・モデル
直近4回（古い順）と目標、仮の次回X・次々回Yを入力。秒は0.01〜599.99、未加算の+2は `12.34+2`、DNF/DNSは最悪値。最速・最遅を除いた3記録の平均を100分の1秒に丸める。2件以上のDNF/DNSはAo5不成立。WCA 9f1/9f8/9f9参考 https://www.worldcubeassociation.org/regulations.htm 。目標未満/以下を選択。単調性と整数二分探索で許容上限を厳密計算し、代表的なXに対するY上限とJSONを出力。サンプルは9/14/16/18秒、sub15、X=14.98、Y=14.50。第1窓14.99、第2窓15.16、固定Yで両窓達成するX上限14.48秒。

## テスト・制約
- `node test.cjs`: 独立Ao5照合1000件、59,999通り全列挙と比較した上限400件、代表点の境界検査、固定20アサーションに合格。
- `python test_browser.py`: PlaywrightとChromiumで同一HTML挿入、サンプル、値変更、結果無効化、JSONダウンロード、DNF、不正入力、リセット、390px幅を検証。JS例外・HTTP(S)要求0件。
- 10分以上、ミリ秒入力、実タイマー、スクランブル、公式大会の資格・順位判定、実測の成功率予測、英語UI、直接file URL起動、他ブラウザは未対応または未検証。練習の重複窓であり公式ラウンドの扱いではない。フロンティア表は代表点のみ。個人情報不要。
