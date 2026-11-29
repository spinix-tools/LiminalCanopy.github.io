# ArgRelay / printf 引数の移植
2026-11-29 | `index.html` をブラウザで開く。インストール・外部API不要。

## 対象・選定理由
アプリ翻訳者、ゲームローカライズ、OSS保守担当。翻訳による語順変更で同型の引数（例: 出発地と到着地）が入れ替わると、型検査だけでは意味上の誤りを発見しにくい。日本語・海外の両方で既存のQAツールやGNUの書式検査が存在し、実務上の需要を示唆する。市場規模・有料利用意向は未測定。

## 競合・差別化仮説
- 国内向け LocaleQA: https://localeqa.com/ja （翻訳ファイルのプレースホルダー等の検査）
- 日本語 gettext 解説: https://ayatakesi.github.io/gettext/0.19.8.1/html/c_002dformat-Flag.html
- 海外 GNU gettext: https://www.gnu.org/software/gettext/manual/gettext.html （msgfmt --check-format は位置指定対応）
- Weblate: https://docs.weblate.org/ja/weblate-5.0.1/user/checks.html （翻訳品質チェック）
- 仮説: 型一致の検査だけでなく、人間が意味の対応を明示し、値・動的幅・動的精度をまとめてPOSIX位置指定へ移植する作業に特化すれば補完ツールとして有用。競合全機能は未確認。

## 機能・制限
番号なしの原文・翻訳草稿（各12000文字、60指定子まで）を解析。翻訳指定子を原文へ1対1で明示対応し、同じ変換型・整数長・動的幅/精度を要求する。%%は保持。静的な表示指定の差は通知。結果をTXT保存。対応は d i u o x X f e g c s、整数長 h hh l ll、幅・精度の *。番号付き入力、%n、その他の形式は対象外。POSIX対応ランタイム向け（ISO CやMSVC一般の互換性は保証しない）。値の意味や実際の型・表示・翻訳品質は検証しない。入力の永続保存・外部送信なし。秘密情報を入力しないこと。

## テスト
`node test.cjs`: 固定15チェックと生成250順列ケース合格。`python test_browser.py`（Playwright、/usr/bin/chromium）: 環境のfile URL制限により同一HTMLをset_contentで読み込み、初期例、TXTダウンロード、重複対応・不正形式拒否、入力変更時の無効化、HTML文字列の非実行、390px表示、JS例外・HTTP要求なしを確認。実際のCランタイムは未検証。例: `%s %s %*.*f` → `%2$s %1$s %5$*3$.*4$f`。

## 重複確認
直近の制作履歴およびGitHubコミット検索 gettext / printf / placeholder / localization / formatrelay に直接の一致なし。全既存ファイルの網羅照合は未実施。
