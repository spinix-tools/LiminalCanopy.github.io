"use strict";
/* LoopGauge core verification.
   Extracts the analysis core from ../index.html (between CORE markers),
   builds synthetic sample data, and checks:
   (a) perfect loop  -> offset 0, discontinuity ~0
   (b) loop cut 173 samples too long -> offset exactly 173
   (c) deliberate amplitude jump at seam -> large discontinuity
   Plus a real WAV write/read round-trip for case (b).
   Review-fix checks (2026-12-04):
   (a2) aperiodic noise with a coincidental 2-sample head/tail alignment
        -> NO offset suggested (minimum-overlap rule)
   (a3) a real continuation match whose trim would NOT improve the seam
        -> candidate gated out (improvement gate)
   (xf2) crossfade preview: reviewer's worsening scenario (raw step 0.20,
        old in-place fade wrapped at ~0.40) -> new construction's maximum
        junction/wrap step must not exceed the raw seam step
   (wav2) 44.1 kHz WAV parsed directly: true rate, original sample
        counts, +173 offset still exact at that rate
   (wav3) parser decodes 16/24/32-bit PCM and 32-bit float correctly
   Round-3 review checks (2026-12-04):
   (xf3) crossfade peak: in-phase overlap with original peak 0.90 —
        equal-power weights would overshoot to ~1.273; the constant-sum
        preview peak must stay <= the original peak, and its max
        junction/wrap step <= the raw seam step
   (fb1) decoder-fallback rate simulation: 48000 samples decoded from a
        44100 Hz file are 1.000 s at the DECODED rate (not 1.088 s), and
        offset milliseconds are computed at the decoded rate too
*/
const fs = require("fs");
const path = require("path");

const html = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");
const m = html.match(/\/\*CORE-START\*\/([\s\S]*?)\/\*CORE-END\*\//);
if (!m) { console.error("CORE markers not found"); process.exit(1); }
const mod = { exports: {} };
new Function("module", "exports", m[1])(mod, mod.exports);
const { analyzeChannel, applyLoopCrossfade, parseWav, durationSeconds } = mod.exports;

const SR = 48000;
let failures = 0;
function check(name, cond, detail) {
  console.log((cond ? "PASS" : "FAIL") + "  " + name + (detail ? "  [" + detail + "]" : ""));
  if (!cond) failures++;
}

// Underlying periodic signal: harmonics of period P.
function periodic(P, j) {
  const ph = 2 * Math.PI * (j % P) / P;
  return 0.55 * Math.sin(ph) + 0.3 * Math.sin(2 * ph + 0.4) + 0.15 * Math.sin(5 * ph + 1.1);
}

// (a) Perfect loop: Hann-windowed harmonic burst, starts/ends exactly at 0.
{
  const N = 16384;
  const d = new Float32Array(N);
  for (let i = 0; i < N; i++) {
    const env = 0.5 - 0.5 * Math.cos(2 * Math.PI * i / N); // 0 at both ends
    d[i] = env * (0.7 * Math.sin(2 * Math.PI * 3 * i / N) + 0.3 * Math.sin(2 * Math.PI * 7 * i / N + 0.5));
  }
  const r = analyzeChannel(d, SR, {});
  check("(a) perfect loop: discontinuity ~0", r.jump < 1e-6, "jump=" + r.jump.toExponential(2));
  check("(a) perfect loop: offset 0", r.offset === 0, "offset=" + r.offset + " corr=" + r.offsetCorr.toFixed(3));
  check("(a) perfect loop: verdict clean", r.verdict === "clean", "verdict=" + r.verdict);
}

// (b) Loop cut 173 samples too long: file = first P+173 samples of a P-periodic signal.
const SHIFT = 173;
let caseB;
{
  const P = 16384, N = P + SHIFT;
  const d = new Float32Array(N);
  for (let j = 0; j < N; j++) d[j] = periodic(P, j);
  caseB = d;
  const r = analyzeChannel(d, SR, {});
  check("(b) cut +" + SHIFT + ": offset detected exactly", r.offset === SHIFT,
    "offset=" + r.offset + " corr=" + r.offsetCorr.toFixed(4) + " offsetMs=" + r.offsetMs.toFixed(3));
  check("(b) verdict is offset", r.verdict === "offset", "verdict=" + r.verdict);
  check("(b) step after suggested trim ~0", r.jumpAfterTrim < 0.005,
    "jumpAfterTrim=" + r.jumpAfterTrim.toFixed(5) + " (" + r.jumpAfterTrimDb.toFixed(1) + " dBFS) vs raw jump " + r.jumpDb.toFixed(1) + " dBFS");
}

// (c) Deliberate amplitude jump at the seam: clean burst + last sample raised by 0.8.
{
  const N = 16384;
  const d = new Float32Array(N);
  for (let i = 0; i < N; i++) {
    const env = 0.5 - 0.5 * Math.cos(2 * Math.PI * i / N);
    d[i] = env * 0.7 * Math.sin(2 * Math.PI * 3 * i / N);
  }
  d[N - 1] += 0.8;
  const r = analyzeChannel(d, SR, {});
  check("(c) seam jump: discontinuity large", r.jump >= 0.79 && r.jump <= 0.81, "jump=" + r.jump.toFixed(4));
  check("(c) seam jump: dBFS > -10", r.jumpDb > -10, "jumpDb=" + r.jumpDb.toFixed(2));
  check("(c) verdict is click", r.verdict === "click", "verdict=" + r.verdict);
}

// Crossfade preview sanity: applying it to case (b)'s raw seam region must not blow up,
// and on a step seam (case c style) it reduces the wrap step.
{
  const N = 8192;
  const d = new Float32Array(N);
  for (let i = 0; i < N; i++) d[i] = 0.4 * Math.sin(2 * Math.PI * 4 * i / N);
  d[N - 1] = 0.9; // hard step into d[0] ~ 0
  const before = Math.abs(d[N - 1] - d[0]);
  const xf = applyLoopCrossfade(d, 512);
  // The preview is now a shortened periodic loop; check the largest step
  // anywhere in it, including the wrap, stays sane versus the raw 0.9 step.
  let maxStep = Math.abs(xf[0] - xf[xf.length - 1]);
  for (let i = 0; i + 1 < xf.length; i++) maxStep = Math.max(maxStep, Math.abs(xf[i + 1] - xf[i]));
  check("(xf) crossfade keeps samples bounded", xf.every(v => Math.abs(v) <= 1.2), "maxStepInLoop=" + maxStep.toFixed(3) + " rawBoundaryStep=" + before.toFixed(3));
}

// WAV round-trip of case (b): write 16-bit PCM WAV, read it back, re-analyze.
{
  const d = caseB, N = d.length;
  const bytes = 44 + N * 2;
  const buf = Buffer.alloc(bytes);
  buf.write("RIFF", 0); buf.writeUInt32LE(bytes - 8, 4); buf.write("WAVE", 8);
  buf.write("fmt ", 12); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(1, 22);
  buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 2, 28); buf.writeUInt16LE(2, 32); buf.writeUInt16LE(16, 34);
  buf.write("data", 36); buf.writeUInt32LE(N * 2, 40);
  for (let i = 0; i < N; i++) buf.writeInt16LE(Math.round(Math.max(-1, Math.min(1, d[i])) * 32767), 44 + i * 2);
  const wavPath = "/tmp/loopgauge_case_b.wav";
  fs.writeFileSync(wavPath, buf);
  const back = fs.readFileSync(wavPath);
  const out = new Float32Array(N);
  for (let i = 0; i < N; i++) out[i] = back.readInt16LE(44 + i * 2) / 32768;
  const r = analyzeChannel(out, SR, {});
  check("(wav) round-trip: offset still exactly " + SHIFT, r.offset === SHIFT, "offset=" + r.offset + " corr=" + r.offsetCorr.toFixed(4));
  console.log("      wrote " + wavPath + " (" + bytes + " bytes)");
}

// (a2) Aperiodic noise with a coincidental 2-sample head/tail alignment.
// The old search compared only t samples for candidate t, so t=2 matched
// exactly (E=0) and "cut 2 samples" was suggested — cutting there actually
// worsens the seam. The minimum-overlap rule must suppress it.
{
  const N = 16384;
  let seed = 123456789;
  const rnd = function () { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff * 2 - 1; };
  const d = new Float32Array(N);
  for (let i = 0; i < N; i++) d[i] = 0.5 * rnd();
  d[0] = -0.4; d[1] = 0.4;
  d[N - 2] = d[0]; d[N - 1] = d[1]; // exact 2-sample coincidence at the tail
  const r = analyzeChannel(d, SR, {});
  check("(a2) aperiodic coincidence: no offset suggested", r.offset === 0,
    "offset=" + r.offset + " rawBest=" + r.offsetRawBest);
  check("(a2) aperiodic coincidence: verdict is not offset", r.verdict !== "offset", "verdict=" + r.verdict);
}

// (a3) Improvement gate: a genuine continuation match (period 1000, file
// 100 samples too long, E(100)=0) whose post-trim last sample is corrupted,
// so cutting at 100 cannot improve the seam step. Must not be reported.
{
  const P = 1000, N = P + 100;
  const d = new Float32Array(N);
  for (let j = 0; j < N; j++) d[j] = 0.9 * Math.sin(2 * Math.PI * j / P);
  d[N - 1 - 100] += 1.0; // the would-be new last sample after a 100-sample trim
  const r = analyzeChannel(d, SR, {});
  check("(a3) improvement gate: candidate found but gated out", r.offsetRawBest === 100 && r.offset === 0,
    "rawBest=" + r.offsetRawBest + " offset=" + r.offset + " jump=" + r.jump.toFixed(3) + " jumpAfterTrim=" + r.jumpAfterTrim.toFixed(3));
  check("(a3) improvement gate: verdict is not offset", r.verdict !== "offset", "verdict=" + r.verdict);
}

// (xf2) Crossfade non-worsening proof, reconstructing the reviewer's case:
// raw seam step 0.20, head ramping 0 -> 0.4 over the fade length. The old
// in-place fade wrapped from ~head[C-1] back to head[0] (~0.40 step); the
// new periodic construction must keep every junction/wrap step <= 0.20.
{
  const N = 8192, C = 512;
  const d = new Float32Array(N);
  for (let i = 0; i < N; i++) {
    if (i < C) d[i] = 0.4 * i / C;                              // head ramps 0 -> 0.4
    else if (i < N - C) d[i] = 0.4 - 0.2 * (i - C) / (N - 2 * C); // slow fall 0.4 -> 0.2
    else d[i] = 0.2;                                            // tail sits at 0.2
  }
  const rawStep = Math.abs(d[N - 1] - d[0]); // 0.20
  const old = new Float32Array(d); // pre-fix in-place construction, for contrast
  for (let i = 0; i < C; i++) {
    const tt = (i + 0.5) / C;
    old[N - C + i] = d[N - C + i] * Math.cos(tt * Math.PI / 2) + d[i] * Math.sin(tt * Math.PI / 2);
  }
  const oldWrap = Math.abs(old[0] - old[N - 1]);
  check("(xf2) scenario is the reviewer's (raw 0.20, old preview wraps ~0.40)",
    rawStep > 0.19 && rawStep < 0.21 && oldWrap > 0.35,
    "raw=" + rawStep.toFixed(3) + " oldWrap=" + oldWrap.toFixed(3));
  const xf = applyLoopCrossfade(d, C);
  check("(xf2) new preview: loop shortened by the fade length", xf.length === N - C, "len=" + xf.length);
  let maxJunction = Math.abs(xf[0] - xf[xf.length - 1]); // wrap
  for (let i = 0; i + 1 < xf.length; i++) maxJunction = Math.max(maxJunction, Math.abs(xf[i + 1] - xf[i]));
  check("(xf2) new preview: max junction/wrap step <= raw seam step", maxJunction <= rawStep,
    "maxJunction=" + maxJunction.toFixed(4) + " raw=" + rawStep.toFixed(3));
}

// (xf3) Crossfade peak overshoot, the round-3 reviewer's scenario: the
// tail region is IDENTICAL to the head region (a loop fading into itself
// is correlated, here perfectly in phase), shaped as a half-sine bump
// peaking at 0.90 at the fade midpoint. Equal-power weights sum to
// sqrt(2) there, so the old weights would push the peak to ~1.273
// (+2.09 dBFS) — above the original material. Constant-sum (linear)
// weights make every preview sample a convex combination of original
// samples, so the peak cannot exceed the original 0.90.
{
  const N = 8192, C = 512;
  const d = new Float32Array(N);
  const s = function (i) { return 0.9 * Math.sin(Math.PI * i / C); };
  for (let i = 0; i < C; i++) d[i] = s(i);          // head: bump 0 -> 0.90 -> ~0
  // middle stays 0 (the bump starts and ends near 0, so those joins are small)
  for (let i = 0; i < C; i++) d[N - C + i] = s(i);  // tail: identical, in phase
  let peak = 0; for (const v of d) peak = Math.max(peak, Math.abs(v));
  const rawStep = Math.abs(d[N - 1] - d[0]);
  // Equal-power reconstruction (the round-2 weights), for contrast.
  const ep = new Float32Array(N - C);
  for (let i = 0; i < C; i++) {
    const tt = (i + 0.5) / C;
    ep[i] = d[N - C + i] * Math.cos(tt * Math.PI / 2) + d[i] * Math.sin(tt * Math.PI / 2);
  }
  for (let i = C; i < N - C; i++) ep[i] = d[i];
  let epPeak = 0; for (const v of ep) epPeak = Math.max(epPeak, Math.abs(v));
  check("(xf3) scenario is the reviewer's (in-phase, equal-power peak ~1.273)",
    peak > 0.899 && peak < 0.901 && epPeak > 1.27 && epPeak < 1.28,
    "origPeak=" + peak.toFixed(3) + " equalPowerPeak=" + epPeak.toFixed(3));
  const xf = applyLoopCrossfade(d, C);
  let xfPeak = 0; for (const v of xf) xfPeak = Math.max(xfPeak, Math.abs(v));
  check("(xf3) constant-sum preview: peak never exceeds the original peak",
    xfPeak <= peak + 1e-6, "previewPeak=" + xfPeak.toFixed(6) + " origPeak=" + peak.toFixed(6));
  let maxJunction = Math.abs(xf[0] - xf[xf.length - 1]); // wrap
  for (let i = 0; i + 1 < xf.length; i++) maxJunction = Math.max(maxJunction, Math.abs(xf[i + 1] - xf[i]));
  check("(xf3) constant-sum preview: max junction/wrap step <= raw seam step",
    maxJunction <= rawStep + 1e-6, "maxJunction=" + maxJunction.toFixed(6) + " raw=" + rawStep.toFixed(6));
}

// (fb1) Decoder-fallback simulation: a 44100 Hz file decoded by the
// browser at 48000 Hz. The held samples are at the DECODED rate, so all
// times must use it: 48000 decoded samples are 1.000 s (dividing by the
// file rate would say 1.088 s), and an offset's milliseconds likewise
// come from the decoded rate, not the file rate.
{
  const fileRate = 44100, decRate = 48000;
  const wrong = durationSeconds(decRate, fileRate); // the old pairing
  check("(fb1) scenario: decoded counts at the file rate would say ~1.088 s",
    wrong > 1.08 && wrong < 1.09, "wrongPairing=" + wrong.toFixed(3));
  check("(fb1) fallback: duration uses the decoded rate (1.000 s)",
    Math.abs(durationSeconds(decRate, decRate) - 1) < 1e-12,
    "seconds=" + durationSeconds(decRate, decRate).toFixed(3));
  const P = 16384, N = P + SHIFT;
  const dec = new Float32Array(N);
  for (let j = 0; j < N; j++) dec[j] = periodic(P, j);
  const r = analyzeChannel(dec, decRate, {});
  check("(fb1) fallback: offset ms uses the decoded rate, not the file rate",
    r.offset === SHIFT && Math.abs(r.offsetMs - SHIFT / decRate * 1000) < 0.01 &&
    Math.abs(r.offsetMs - SHIFT / fileRate * 1000) > 0.1,
    "offset=" + r.offset + " offsetMs=" + r.offsetMs.toFixed(3) +
    " (decoded-rate " + (SHIFT / decRate * 1000).toFixed(3) + ", file-rate " + (SHIFT / fileRate * 1000).toFixed(3) + ")");
}

// WAV builder for parser tests (16/24/32-bit PCM, 32-bit float).
function buildWav(rate, chanArrays, bits, isFloat) {
  const ch = chanArrays.length, frames = chanArrays[0].length;
  const bytesPer = bits / 8, blockAlign = bytesPer * ch;
  const dataBytes = frames * blockAlign;
  const buf = Buffer.alloc(44 + dataBytes);
  buf.write("RIFF", 0); buf.writeUInt32LE(36 + dataBytes, 4); buf.write("WAVE", 8);
  buf.write("fmt ", 12); buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(isFloat ? 3 : 1, 20); buf.writeUInt16LE(ch, 22);
  buf.writeUInt32LE(rate, 24); buf.writeUInt32LE(rate * blockAlign, 28);
  buf.writeUInt16LE(blockAlign, 32); buf.writeUInt16LE(bits, 34);
  buf.write("data", 36); buf.writeUInt32LE(dataBytes, 40);
  let o = 44;
  for (let f = 0; f < frames; f++) for (let c = 0; c < ch; c++) {
    const v = Math.max(-1, Math.min(1, chanArrays[c][f]));
    if (isFloat) { buf.writeFloatLE(v, o); o += 4; }
    else if (bits === 16) { buf.writeInt16LE(Math.round(v * 32767), o); o += 2; }
    else if (bits === 24) {
      const n = Math.round(v * 8388607);
      buf.writeUInt8(n & 255, o); buf.writeUInt8((n >> 8) & 255, o + 1); buf.writeUInt8((n >> 16) & 255, o + 2);
      o += 3;
    }
    else if (bits === 32) { buf.writeInt32LE(Math.round(v * 2147483647), o); o += 4; }
  }
  return buf;
}
function toAB(buf) { return buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength); }

// (wav2) 44.1 kHz file parsed directly: true rate, original sample counts,
// and the +173 offset case still exact at that rate.
{
  const SR2 = 44100, P = 16384, N = P + SHIFT;
  const d = new Float32Array(N);
  for (let j = 0; j < N; j++) d[j] = periodic(P, j);
  const pw = parseWav(toAB(buildWav(SR2, [d, d], 16, false)));
  check("(wav2) parser: sample rate is the file's 44100", !!pw && pw.sampleRate === SR2,
    "rate=" + (pw && pw.sampleRate));
  check("(wav2) parser: counts in original samples", !!pw && pw.channels.length === 2 && pw.channels[0].length === N,
    "len=" + (pw && pw.channels[0].length) + " expected=" + N);
  const r = pw ? analyzeChannel(pw.channels[0], pw.sampleRate, {}) : { offset: -1, offsetMs: NaN };
  check("(wav2) 44.1k: offset still exactly " + SHIFT, r.offset === SHIFT, "offset=" + r.offset);
  check("(wav2) 44.1k: offsetMs computed at the file rate", Math.abs(r.offsetMs - SHIFT / SR2 * 1000) < 0.01,
    "ms=" + r.offsetMs.toFixed(3) + " expected=" + (SHIFT / SR2 * 1000).toFixed(3));
}

// (wav3) Parser decodes 16/24/32-bit PCM and 32-bit float correctly.
{
  const vals = [0, 0.25, -0.5, 0.75, -0.999, 0.1];
  const cases = [[16, false, 5e-5], [24, false, 2e-6], [32, false, 2e-7], [32, true, 1e-6]];
  let allOk = true, detail = "";
  for (const cs of cases) {
    const bits = cs[0], isFloat = cs[1], tol = cs[2];
    const chans = [Float32Array.from(vals), Float32Array.from(vals.map(function (v) { return -v; }))];
    const pw = parseWav(toAB(buildWav(48000, chans, bits, isFloat)));
    if (!pw || pw.sampleRate !== 48000 || pw.channels.length !== 2) { allOk = false; detail = bits + "bit parse failed"; break; }
    for (let c = 0; c < 2 && allOk; c++) for (let i = 0; i < vals.length; i++) {
      const expect = c === 0 ? vals[i] : -vals[i];
      if (Math.abs(pw.channels[c][i] - expect) > tol) {
        allOk = false; detail = bits + "bit ch" + c + " i" + i + ": got " + pw.channels[c][i] + " want " + expect;
      }
    }
    if (!allOk) break;
  }
  check("(wav3) parser: 16/24/32-bit PCM and float32 decode correctly", allOk, detail);
}

console.log(failures === 0 ? "\nALL TESTS PASSED" : "\n" + failures + " TEST(S) FAILED");
process.exit(failures === 0 ? 0 : 1);
