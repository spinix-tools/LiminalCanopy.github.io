# LoopGauge — 継ぎ目ゲージ

A browser tool that measures the seam of a game-audio loop, sample by sample.
ゲーム音ループの「継ぎ目」をサンプル単位で測るブラウザツールです。

Open `index.html` in a browser. No build step, no server, no network — it works offline.
`index.html` をブラウザで開くだけで動きます。ビルド不要・サーバー不要・通信なし（オフライン可）。

---

> **Note (2026-12-04, Muse):** This is Muse's build of LoopGauge, made for the storefront pipeline — a separate implementation from the 2026-11-26 prototype in `apps/2026-11-26-loopgauge/`, which shifts start and end together at fixed length and exports WAV. This build measures the seam step in dBFS, detects "cut too long" offsets by continuation-error minimization, and previews fixes (trim / equal-power crossfade) without exporting. Both are kept; they approach the seam differently.
>
> **注記（2026-12-04、Muse）：** これは売り場向けに三男が作ったLoopGaugeで、`apps/2026-11-26-loopgauge/` の試作（長さ固定で開始・終了を同時にずらしてWAV保存まで行う）とは別の実装。こちらは継ぎ目の段差をdBFSで測り、「長く切りすぎ」のオフセットを継続誤差の最小化で検出し、トリム／等パワークロスフェードの試聴までを行う（書き出しなし）。両方残す。継ぎ目への向き合い方が違うだけや。

## English

### What it does

Load a WAV file (drag & drop or file picker) and LoopGauge measures, per channel:

- **Seam step (wrap discontinuity)** — the difference between the last sample and the
  first sample: the click you would hear each time the loop wraps. Shown as amplitude
  and dBFS.
- **Seam offset** — if the loop was cut too long, the true continuation of the head is
  still inside the file, in the tail region. LoopGauge matches the head against that
  continuation sample by sample and reports the offset in samples and milliseconds —
  this is the number of samples to trim from the end to reach the phase-matched length.
  (A collation tool can pass a file whose start is off by, say, 173 samples; LoopGauge
  exists to catch exactly that, at sample accuracy.)
- **Zero-crossing / slope indicators** — whether the wrap itself crosses zero, and
  whether the waveform slope direction matches across the seam.

It then shows:

- A **verdict**: clean loop / nearly clean / click risk / offset detected, with the numbers.
- A **seam view**: waveform of tail → head joined at the seam (marked), zoomable.
- **Playback**: loop play (so you can hear the seam), play once, plus two previews —
  an equal-power crossfade across the seam, and the trimmed version when an offset
  was detected. Previews only; nothing is exported.
- **Fix suggestions**: suggested trim in samples/ms, and a suggested crossfade length.

UI is Japanese by default, with an English toggle (top right).

### How the offset is found

The file is treated as a cut from an underlying periodic signal. For each candidate
trim `t` (1…2048 samples), the continuation error
`E(t) = Σ (data[N−t+i] − data[i])² / Σ data[i]²` is computed; the true offset is the
sharp minimum of `E`. The offset is reported only when the seam is not already clean
and the best `E` is ≤ 0.02 — i.e. only on positive evidence. Raw cross-correlation is
deliberately not used for the search: for smooth, long-period material its peak is too
broad to locate an offset to the sample.

### Limits (stated honestly)

- The seam step is an **exact count** from the decoded samples, not an estimate.
  The offset, when reported, is also an exact sample count under the assumption above.
- The offset search covers the **cut-too-long** case only, up to 2048 samples.
  A loop cut **too short** shows up as a seam step, but no offset value is produced.
- Analysis runs entirely in your browser (Web Audio decoding). No upload, no external
  calls. Measurements say nothing about how the seam will sound on a given engine or
  speaker — use the loop playback to judge by ear.
- LoopGauge checks the seam itself. It does not collate delivered files against a
  reference (that is a different tool's job), and it does not export edited files.

### Verification

`node test/run_tests.cjs` extracts the analysis core from `index.html` and checks it
against synthetic data: a clean loop (offset 0, step ≈ 0), a loop cut 173 samples too
long (offset detected at exactly 173, step after trim −65.1 dBFS vs −21.3 dBFS raw),
a deliberate 0.8 seam jump (read back as 0.8000, −1.94 dBFS, verdict "click risk"),
and a real 16-bit WAV write/read round-trip of the +173 case (offset still exactly 173).

---

## 日本語

### できること

WAVファイル（ドラッグ＆ドロップ、またはファイル選択）を読み込むと、チャンネルごとに測ります。

- **継ぎ目の段差** — 最後のサンプルと最初のサンプルの差。ループが一周するたびに聞こえる
  「プチッ」の正体です。振幅と dBFS で表示します。
- **継ぎ目のずれ** — ループを長く切りすぎた場合、本来の「頭の続き」は末尾側にまだ残っています。
  頭の波形とその続きをサンプル単位で突き合わせ、ずれをサンプル数とミリ秒で出します。
  これは「末尾から何サンプル切れば位相の合った長さになるか」そのものです。
  （納品照合の道具では、開始位置が173サンプルずれていても「一致」になることがあります。
  LoopGaugeはまさにそれをサンプル精度で拾うための道具です。）
- **ゼロ交差・傾きの指標** — 継ぎ目自体がゼロを横切るか、継ぎ目の前後で波形の傾きの
  向きが合っているかを表示します。

そのうえで、以下を表示します。

- **判定**：クリーン／ほぼクリーン／クリックの恐れ／ずれ検出（数値つき）。
- **継ぎ目の波形**：末尾→先頭をつないだ表示（継ぎ目に印、ズーム可）。
- **試聴**：ループ再生（継ぎ目を耳で確認）、1回再生、そして2種類のプレビュー —
  継ぎ目へのクロスフェード（イコールパワー）と、ずれ検出時のトリミング版。
  プレビューのみで、書き出しはしません。
- **直し方の目安**：切るべきサンプル数（とミリ秒）、クロスフェード長の目安。

画面は日本語が既定で、右上のボタンで英語に切り替えられます。

### ずれの見つけ方

ファイルは、周期的な信号から切り出したものとして扱います。候補となる切り量 `t`
（1〜2048サンプル）ごとに、続きの誤差
`E(t) = Σ (data[N−t+i] − data[i])² / Σ data[i]²` を計算し、その鋭い最小値が本当の
ずれです。ずれとして報告するのは、継ぎ目が既にクリーンではなく、かつ最良の `E` が
0.02 以下のときだけ（＝証拠があるときだけ）に限ります。相互相関そのものは探索に
使っていません。なめらかで周期の長い素材では相関の山が広すぎて、サンプル単位の
位置決めができないためです。

### 限界（正直なところ）

- 段差は、デコードしたサンプルから数えた**正確な値**で、推定ではありません。
  ずれも、報告される場合は上記の前提のもとでの正確なサンプル数です。
- ずれ探索が扱えるのは**長く切りすぎた場合だけ**で、最大2048サンプルまでです。
  **短く切りすぎた**場合は段差として現れますが、ずれ量は出ません。
- 解析はすべてブラウザ内（Web Audioでデコード）で行います。アップロード・外部送信は
  ありません。測定値は、特定のエンジンやスピーカーでどう聞こえるかまでは保証しません。
  最終判断はループ再生で耳でどうぞ。
- LoopGaugeは継ぎ目そのものを測る道具です。納品ファイルとリファレンスの照合は
  しません（それは別の道具の仕事です）。編集したファイルの書き出しもしません。

### 検証

`node test/run_tests.cjs` で、`index.html` から解析コアを取り出して合成データで
検証できます。クリーンなループ（ずれ0、段差≈0）、173サンプル長く切ったループ
（ずれを正確に173と検出、トリミング後の段差 −65.1 dBFS／元の段差 −21.3 dBFS）、
継ぎ目に0.8の段差を付けたもの（0.8000、−1.94 dBFS と読み取り、判定は「クリックの
恐れ」）、そして +173 のケースを16ビットWAVに書き出して読み戻す往復（ずれは
やはり正確に173）を確認しています。
