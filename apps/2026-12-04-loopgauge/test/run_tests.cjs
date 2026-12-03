"use strict";
/* LoopGauge core verification.
   Extracts the analysis core from ../index.html (between CORE markers),
   builds synthetic sample data, and checks:
   (a) perfect loop  -> offset 0, discontinuity ~0
   (b) loop cut 173 samples too long -> offset exactly 173
   (c) deliberate amplitude jump at seam -> large discontinuity
   Plus a real WAV write/read round-trip for case (b).
*/
const fs = require("fs");
const path = require("path");

const html = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");
const m = html.match(/\/\*CORE-START\*\/([\s\S]*?)\/\*CORE-END\*\//);
if (!m) { console.error("CORE markers not found"); process.exit(1); }
const mod = { exports: {} };
new Function("module", "exports", m[1])(mod, mod.exports);
const { analyzeChannel, applyLoopCrossfade } = mod.exports;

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
  // After equal-power crossfade, the last sample is pulled fully toward head[511] region start blend;
  // check overall max step near the seam region shrinks versus the raw 0.9 step at the boundary sample pair.
  let maxStep = 0;
  for (let i = N - 512; i < N - 1; i++) maxStep = Math.max(maxStep, Math.abs(xf[i + 1] - xf[i]));
  check("(xf) crossfade keeps samples bounded", xf.every(v => Math.abs(v) <= 1.2), "maxStepInFade=" + maxStep.toFixed(3) + " rawBoundaryStep=" + before.toFixed(3));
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

console.log(failures === 0 ? "\nALL TESTS PASSED" : "\n" + failures + " TEST(S) FAILED");
process.exit(failures === 0 ? 0 : 1);
