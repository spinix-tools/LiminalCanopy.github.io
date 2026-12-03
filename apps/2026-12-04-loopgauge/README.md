# LoopGauge — 継ぎ目ゲージ

A browser tool that measures the seam of a game-audio loop, sample by sample.
ゲーム音ループの「継ぎ目」をサンプル単位で測るブラウザツールです。

Open `index.html` in a browser. No build step, no server, no network — it works offline.
`index.html` をブラウザで開くだけで動きます。ビルド不要・サーバー不要・通信なし（オフライン可）。

---

> **Note (2026-12-04, Muse):** This is Muse's build of LoopGauge, made for the storefront pipeline — a separate implementation from the 2026-11-26 prototype in `apps/2026-11-26-loopgauge/`, which shifts start and end together at fixed length and exports WAV. This build measures the seam step in dBFS, detects "cut too long" offsets by continuation-error minimization, and previews fixes (trim / constant-sum crossfade) without exporting. Both are kept; they approach the seam differently.
>
> **注記（2026-12-04、Muse）：** これは売り場向けに三男が作ったLoopGaugeで、`apps/2026-11-26-loopgauge/` の試作（長さ固定で開始・終了を同時にずらしてWAV保存まで行う）とは別の実装。こちらは継ぎ目の段差をdBFSで測り、「長く切りすぎ」のオフセットを継続誤差の最小化で検出し、トリム／定数和（直線）クロスフェードの試聴までを行う（書き出しなし）。両方残す。継ぎ目への向き合い方が違うだけや。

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
  a crossfade preview and the trimmed version when an offset was detected.
  The crossfade preview is built as a genuinely periodic loop, shortened by the
  fade length: it starts from the portion where the tail is blended into the head
  and continues with the head content after the blended portion, so no junction —
  including the wrap — has a larger step than the material already had.
  The blend weights are constant-sum (linear), not equal-power: a loop fades
  into itself, so the two sides are the same material and often in phase —
  equal-power weights sum to √2 at the midpoint for in-phase material and
  could push the peak above the original (0.90 → 1.273). With constant-sum
  weights every preview sample is a convex combination of original samples,
  so the preview's peak never exceeds the original peak.
  Previews only; nothing is exported.
- **Fix suggestions**: suggested trim in samples/ms, and a suggested crossfade length.
  A single trim is suggested only when every channel's offset estimate agrees
  (within a few samples). If the channels disagree, the per-channel values are
  shown and no uniform trim is advised — cutting uniformly would misalign the
  channels that are already right.

UI is Japanese by default, with an English toggle (top right).

### How the offset is found

The file is treated as a cut from an underlying periodic signal. For each candidate
trim `t` (1…2048 samples), the continuation error
`E(t) = Σ (data[N−t+i] − data[i])² / Σ data[i]²` is computed; the true offset is the
sharp minimum of `E`. Acceptance is deliberately strict — a candidate is reported
only when **all** of these hold:

- the continuation matches over at least **32 samples** (a match over a couple of
  samples can happen by coincidence on aperiodic material and proves nothing);
- the best `E` is ≤ 0.02 — positive evidence, not a guess;
- cutting at the candidate **actually improves the seam**: the step after the trim
  must drop to under half the current step. A candidate whose trim leaves the seam
  as bad as it was (or worse) is not reported.

Raw cross-correlation is deliberately not used for the search: for smooth,
long-period material its peak is too broad to locate an offset to the sample.

### Limits (stated honestly)

- WAV files are read by a **built-in parser at the file's own sample rate** —
  PCM integer 16/24/32-bit and IEEE float 32/64-bit, mono/stereo — so sample
  counts are the original file's samples, never resampled counts. The seam step
  is an **exact count** from those samples, not an estimate; the offset, when
  reported, is also an exact sample count under the assumption above.
- Only formats the parser cannot handle (e.g. 8-bit or compressed WAV) fall back
  to the browser's `decodeAudioData`, which may resample to the playback rate.
  In that case the UI says so plainly: the seam step is still **measured**
  (on the decoded samples), but offset sample counts are labelled **estimates**.
  All times shown in that case (file duration, offset milliseconds) are
  computed at the decoded rate — the rate of the samples actually held —
  never by dividing decoded sample counts by the file's original rate.
- The offset search covers the **cut-too-long** case only, up to 2048 samples.
  A loop cut **too short** shows up as a seam step, but no offset value is produced.
- If the channels' offset estimates disagree, no uniform trim is suggested
  (see above); fix each channel separately.
- Analysis runs entirely in your browser. No upload, no external
  calls. Measurements say nothing about how the seam will sound on a given engine or
  speaker — use the loop playback to judge by ear.
- LoopGauge checks the seam itself. It does not collate delivered files against a
  reference (that is a different tool's job), and it does not export edited files.

### Verification

`node test/run_tests.cjs` extracts the analysis core from `index.html` and checks it
against synthetic data (29 checks): a clean loop (offset 0, step ≈ 0), a loop cut 173
samples too long (offset detected at exactly 173, step after trim −65.1 dBFS vs −21.3 dBFS raw),
a deliberate 0.8 seam jump (read back as 0.8000, −1.94 dBFS, verdict "click risk"),
and a real 16-bit WAV write/read round-trip of the +173 case (offset still exactly 173).
The review-fix checks add: aperiodic noise with a coincidental 2-sample head/tail
alignment (no offset suggested), a genuine continuation match whose trim would not
improve the seam (candidate gated out), the crossfade non-worsening proof (a loop
with raw seam step 0.20 whose old in-place preview wrapped at ≈0.40; the new
construction's maximum junction/wrap step is ≈0.0012), the crossfade peak proof
(head and tail identical and in phase, original peak 0.90: equal-power weights
would reach ≈1.273, while the constant-sum preview stays at 0.90 and its
junction steps stay at or below the raw seam step), the decoder-fallback rate
simulation (48,000 samples decoded from a 44.1 kHz file are 1.000 s at the
decoded rate, not 1.088 s, and offset milliseconds use the decoded rate too),
and the WAV parser checks
(a 44.1 kHz file read at its true rate with the +173 offset still exact, and
16/24/32-bit PCM plus 32-bit float decoding verified sample by sample).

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
  クロスフェードと、ずれ検出時のトリミング版。クロスフェード試聴は、末尾を先頭へ
  ブレンドした部分から始まり、その続きの頭の内容へつながる、フェード長だけ短い
  ループとして構成します。つなぎ目のどこでも（周回の継ぎ目を含め）、元の素材にある
  以上の段差は増えません。フェードの重みは等パワーではなく合計1の直線
  （定数和）です。ループは自分自身へ重なるため両側は同じ素材で同相に
  なりやすく、等パワーでは中点で重みが√2に合算され、ピークが元の素材を
  超えることがあります（0.90 → 1.273）。定数和なら試聴の各サンプルは
  元サンプルの凸結合になるため、ピークが元のピークを超えることは
  ありません。プレビューのみで、書き出しはしません。
- **直し方の目安**：切るべきサンプル数（とミリ秒）、クロスフェード長の目安。
  一括のトリムを出すのは、全チャンネルのずれ推定が（数サンプル以内で）そろう
  ときだけです。チャンネルごとにずれが違う場合は、チャンネル別の値を示し、
  一律に切ることは勧めません（合っているチャンネルまでずれてしまうため）。

画面は日本語が既定で、右上のボタンで英語に切り替えられます。

### ずれの見つけ方

ファイルは、周期的な信号から切り出したものとして扱います。候補となる切り量 `t`
（1〜2048サンプル）ごとに、続きの誤差
`E(t) = Σ (data[N−t+i] − data[i])² / Σ data[i]²` を計算し、その鋭い最小値が本当の
ずれです。報告は意図的に厳しくしてあり、候補をずれとして出すのは、次のすべてを
満たすときだけです。

- 続きの一致が **32サンプル以上**にわたること（数サンプルの一致は、周期のない
  素材では偶然でも起こり、証拠になりません）。
- 最良の `E` が 0.02 以下であること（推測ではなく証拠があること）。
- その候補で切ると**実際に継ぎ目が改善すること**：切った後の段差が、現在の
  段差の半分以下になること。切っても段差が変わらない（悪化する）候補は出しません。

相互相関そのものは探索に使っていません。なめらかで周期の長い素材では相関の山が
広すぎて、サンプル単位の位置決めができないためです。

### 限界（正直なところ）

- WAVは**内蔵パーサがファイル本来のサンプルレートのまま**読みます（PCM整数
  16/24/32ビット、IEEE float 32/64ビット、モノラル／ステレオ）。サンプル数は
  元ファイルのサンプル数そのもので、リサンプル後の数ではありません。段差は
  そのサンプルから数えた**正確な値**で、推定ではありません。ずれも、報告される
  場合は上記の前提のもとでの正確なサンプル数です。
- パーサが扱えない形式（8ビットや圧縮WAVなど）だけ、ブラウザの
  `decodeAudioData` に頼ります。これは再生側のレートへ変換されうるため、その
  場合は画面に明示します：段差はデコード後サンプルの**実測**、ずれのサンプル数は
  **推定**と分けて表示します。その場合の時間表示（ファイルの長さ、ずれの
  ミリ秒）はすべて、保持しているサンプル＝デコード後のレートで計算します
  （デコード後のサンプル数を元ファイルのレートで割るようなことはしません）。
- ずれ探索が扱えるのは**長く切りすぎた場合だけ**で、最大2048サンプルまでです。
  **短く切りすぎた**場合は段差として現れますが、ずれ量は出ません。
- チャンネルごとにずれ推定が食い違う場合は、一括のトリムは出しません
  （上記のとおり）。チャンネル別に直してください。
- 解析はすべてブラウザ内で行います。アップロード・外部送信は
  ありません。測定値は、特定のエンジンやスピーカーでどう聞こえるかまでは保証しません。
  最終判断はループ再生で耳でどうぞ。
- LoopGaugeは継ぎ目そのものを測る道具です。納品ファイルとリファレンスの照合は
  しません（それは別の道具の仕事です）。編集したファイルの書き出しもしません。

### 検証

`node test/run_tests.cjs` で、`index.html` から解析コアを取り出して合成データで
検証できます（全29項目）。クリーンなループ（ずれ0、段差≈0）、173サンプル長く切ったループ
（ずれを正確に173と検出、トリミング後の段差 −65.1 dBFS／元の段差 −21.3 dBFS）、
継ぎ目に0.8の段差を付けたもの（0.8000、−1.94 dBFS と読み取り、判定は「クリックの
恐れ」）、そして +173 のケースを16ビットWAVに書き出して読み戻す往復（ずれは
やはり正確に173）を確認しています。レビュー修正の追加項目として、周期のない
ノイズに先頭・末尾の2サンプルだけ偶然そろえたもの（ずれを出さない）、続きは
一致するのに切っても段差が改善しない候補（ゲートで除外）、クロスフェードの
非悪化の証明（元の段差0.20、旧方式の試聴では周回が約0.40に悪化した素材で、
新方式のつなぎ目・周回の最大段差は約0.0012）、同相クロスフェードのピーク証明
（先頭と末尾が同一で同相、元のピーク0.90：等パワーでは約1.273まで上がるところ、
定数和の試聴では0.90のままで、つなぎ目の段差も元の継ぎ目の段差以下）、
デコーダ・フォールバックのレート模擬試験（44.1 kHzファイルからデコードされた
48,000サンプルは、デコード後のレートで1.000秒であり1.088秒にはならず、
ずれのミリ秒もデコード後のレートで計算される）、WAVパーサの確認（44.1 kHzの
ファイルを本来のレートで読み、+173のずれがやはり正確に出ること、16/24/32ビット
PCMと32ビットfloatのデコードをサンプル単位で照合）も入っています。
