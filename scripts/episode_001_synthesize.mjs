#!/usr/bin/env node
/* Local, non-impersonating narration. See production/episode-001/audio/audio-plan.md.
 * Install kokoro-js@1.2.1 and kokoro-q8-shards@1.0.0 under LIN4CRE_NODE_DIR.
 * Assemble and SHA-check the ONNX model and its companion files as documented.
 */
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { createRequire } from 'node:module';

const root = process.cwd();
const nodeDir = path.resolve(process.env.LIN4CRE_NODE_DIR || '.cache/episode-001/node');
const modelDir = path.resolve(process.env.LIN4CRE_MODEL_DIR || '.cache/episode-001/model');
const cache = path.resolve('.cache/episode-001/audio');
// Fixed here and in build_episode_001.py's timing metadata. If changing the
// voice or speed for a new edit, update both and redo audio/rights review.
const voice = 'bf_emma';
const speed = 0.90;
const require = createRequire(path.join(nodeDir, 'package.json'));
const { KokoroTTS } = require('kokoro-js');
const source = JSON.parse(fs.readFileSync('production/episode-001/script/beats.json', 'utf8'));
const sha = x => crypto.createHash('sha256').update(x).digest('hex');
const onnx = fs.readFileSync(path.join(modelDir, 'onnx/model_quantized.onnx'));
if (sha(onnx) !== 'fbae9257e1e05ffc727e951ef9b9c98418e6d79f1c9b6b13bd59f5c9028a1478') throw new Error('Unexpected Kokoro model checksum');
fs.mkdirSync(cache, { recursive: true });
const planPath = path.join(cache, 'chunks.json');
const old = fs.existsSync(planPath) ? JSON.parse(fs.readFileSync(planPath, 'utf8')) : [];

// Captions are timed from synthesized samples, not a guessed reading speed.
// Avoid splitting a named episode or stranding an article at a phrase boundary.
// A comma at a non-punctuation split is a TTS-only prosody hint, not spoken text.
const protectedNames = [
  'South Park Studios', 'South Park', 'An Elephant Makes Love to a Pig',
  'Cherokee Hair Tampons', 'Cartman Joins NAMBLA', 'Cartman Gets an Anal Probe',
  'Scott Tenorman Must Die', 'Mysterion Rises', 'Super Fun Time', 'Goth Kids 3',
  'The Big Fix', 'Tweek versus Craig', 'Tweek x Craig', 'Cow Days',
  'Dead Celebrities', 'Cartmanland',
];
function adjustBoundary(remaining, position) {
  let at = position;
  const lower = remaining.toLowerCase();
  for (const name of protectedNames) {
    const phrase = name.toLowerCase();
    for (let pos = lower.indexOf(phrase); pos !== -1; pos = lower.indexOf(phrase, pos + 1)) {
      const end = pos + phrase.length;
      if (pos < at && at < end) at = end <= 84 ? end : pos;
    }
  }
  const dangling = /\s+(?:a|an|the|and|or|but|to|in|of|at|by|with|for|from|as|than|his|her|its|their|that|into|is|was|does|did|had|she|he|it|they|not)\s*$/i;
  for (;;) {
    const m = dangling.exec(remaining.slice(0, at));
    if (!m || m.index < 25) break;
    at = m.index;
  }
  return at;
}
function splitCaption(sentence) {
  const out = [];
  let remaining = sentence.trim();
  while (remaining.length > 84) {
    const clauses = [...remaining.matchAll(/[,;:]\s+/g)].map(m => m.index + 1).filter(i => i >= 42 && i <= 84);
    let at = clauses.length ? clauses.at(-1) : remaining.lastIndexOf(' ', 84);
    // Do not leave the first word of a new sentence at the end of the previous cue.
    const ends = [...remaining.slice(0, at).matchAll(/[.!?]\s+/g)].map(m => m.index + 1).filter(i => i >= 30);
    if (ends.length && at - ends.at(-1) < 16) at = ends.at(-1);
    at = adjustBoundary(remaining, at);
    const tail = remaining.slice(at).trim();
    if (tail.length < 15 && !/[.!?]$/.test(remaining.slice(0, at).trim())) {
      at = adjustBoundary(remaining, remaining.lastIndexOf(' ', Math.min(at, remaining.length - 22)));
    }
    if (at < 20) throw new Error('Cannot wrap narration safely');
    out.push(remaining.slice(0, at).trim());
    remaining = remaining.slice(at).trim();
  }
  if (remaining) out.push(remaining);
  return out;
}
const chunks = [];
for (const section of source.sections) {
  for (const sentence of section.sentences) {
    const pieces = splitCaption(sentence);
    pieces.forEach((text, index) => {
      const continuation = index < pieces.length - 1 && !/[,:;.!?]$/.test(text);
      const input = continuation ? text + ',' : text;
      const i = chunks.length;
      const key = sha(JSON.stringify({ input, voice, speed, model:'kokoro-q8-fbae9257', format:1 }));
      chunks.push({index:i, section:section.id, text, input, key, wav:path.join(cache, `key-${key}.wav`)});
    });
  }
}
// Reuse by content key rather than array position: moving a boundary must not
// invalidate every later phrase. Import the older numbered cache before writing
// the new manifest, so an interrupted run can be resumed safely.
const cacheIndexPath = path.join(cache, 'key-index.json');
const cacheIndex = fs.existsSync(cacheIndexPath) ? JSON.parse(fs.readFileSync(cacheIndexPath, 'utf8')) : {};
for (const previous of old) {
  if (!previous.key || previous.sample_rate !== 24000 || !(previous.samples > 0) || !fs.existsSync(previous.wav)) continue;
  const dest = path.join(cache, `key-${previous.key}.wav`);
  if (path.resolve(previous.wav) !== dest && !fs.existsSync(dest)) fs.copyFileSync(previous.wav, dest);
  cacheIndex[previous.key] = { samples:previous.samples, sample_rate:previous.sample_rate, wav:dest };
}
fs.writeFileSync(cacheIndexPath, JSON.stringify(cacheIndex, null, 2));
console.log(`Kokoro ${voice} speed ${speed}: ${chunks.length} timed chunks`);
let tts = null;
const results = [];
for (const ch of chunks) {
  const previous = cacheIndex[ch.key];
  if (previous && previous.sample_rate === 24000 && previous.samples > 0 && fs.existsSync(ch.wav)) {
    results.push({...ch, samples:previous.samples, sample_rate:previous.sample_rate});
  } else {
    if (!tts) tts = await KokoroTTS.from_pretrained(modelDir, { dtype:'q8', device:'cpu' });
    const audio = await tts.generate(ch.input, { voice, speed });
    if (audio.sampling_rate !== 24000 || !audio.audio.length) throw new Error(`Bad audio chunk ${ch.index}`);
    audio.save(ch.wav);
    const record = {...ch, samples:audio.audio.length, sample_rate:audio.sampling_rate};
    results.push(record);
    cacheIndex[ch.key] = {samples:record.samples, sample_rate:record.sample_rate, wav:ch.wav};
    fs.writeFileSync(cacheIndexPath, JSON.stringify(cacheIndex, null, 2));
  }
  if (ch.index % 5 === 0 || ch.index === chunks.length - 1) {
    fs.writeFileSync(planPath, JSON.stringify(results, null, 2));
    console.log(`Prepared ${ch.index + 1}/${chunks.length} (${ch.section})`);
  }
}
fs.writeFileSync(planPath, JSON.stringify(results, null, 2));
console.log(`Complete: ${results.reduce((n,c)=>n+c.samples/c.sample_rate,0).toFixed(2)}s of speech before editorial pauses`);
