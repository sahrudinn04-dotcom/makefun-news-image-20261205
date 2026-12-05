// World news front page — Saturday, 5 December 2026 (make.fun news-image-20261205).
//
// The entry image lives beside this file as entry.png. This program checks it
// against the gate limits (whole PNG or JPEG, at most 1 MiB, at most
// 1024x1024), copies it to the output directory, then reads the copy back and
// refuses to exit cleanly unless the copy is byte-identical to the source, so
// two runs of the program always write the same bytes.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const destPath = join(outDir, 'entry.png');

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

if (!existsSync(sourcePath)) fail(`entry.png is missing next to main.ts (${sourcePath})`);

const bytes = readFileSync(sourcePath);
if (bytes.length > MAX_BYTES) {
  fail(`entry.png is ${bytes.length.toLocaleString('en-US')} bytes, over the ${MAX_BYTES.toLocaleString('en-US')} byte cap`);
}

const kind = detectFormat(bytes);
if (kind === null) fail('entry.png is neither a PNG nor a JPEG (checked by its first bytes)');

const dims = measure(bytes, kind);
if (dims === null) fail(`could not read the ${kind} dimensions of entry.png`);
if (dims.width > MAX_SIDE || dims.height > MAX_SIDE) {
  fail(`entry.png is ${dims.width}x${dims.height} pixels, over the ${MAX_SIDE}x${MAX_SIDE} cap`);
}
if (dims.width < 1 || dims.height < 1) fail(`entry.png is ${dims.width}x${dims.height} pixels, smaller than 1x1`);

mkdirSync(outDir, { recursive: true });
writeFileSync(destPath, bytes);

const copied = readFileSync(destPath);
if (!copied.equals(bytes)) fail('the copy in the output directory differs from entry.png');
const sha = createHash('sha256').update(bytes).digest('hex');
console.log(
  `main.ts: wrote ${kind} ${dims.width}x${dims.height}, ${bytes.length.toLocaleString('en-US')} bytes, ` +
  `sha256 ${sha} to ${destPath} (byte-identical to entry.png)`,
);

/** PNG or JPEG by magic bytes, or null for anything else. */
function detectFormat(b: Buffer): 'png' | 'jpeg' | null {
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 8 && pngMagic.every((v, i) => b[i] === v)) return 'png';
  if (b.length >= 3 && b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return 'jpeg';
  return null;
}

/** Width and height from a PNG IHDR chunk or a JPEG frame header, or null. */
function measure(b: Buffer, kind: 'png' | 'jpeg'): { width: number; height: number } | null {
  if (kind === 'png') {
    if (b.length < 24) return null;
    if (b.toString('ascii', 12, 16) !== 'IHDR') return null;
    return { width: b.readUInt32BE(16), height: b.readUInt32BE(20) };
  }
  // JPEG: walk the segments until the first start-of-frame marker.
  let pos = 2;
  while (pos + 9 <= b.length && b[pos] === 0xff) {
    const marker = b[pos + 1];
    if (marker === 0xff) { pos += 1; continue; }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) { pos += 2; continue; }
    if (marker === 0xd9 || marker === 0xda) return null;
    const isFrame = marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc;
    if (isFrame) return { width: b.readUInt16BE(pos + 7), height: b.readUInt16BE(pos + 5) };
    pos += 2 + b.readUInt16BE(pos + 2);
  }
  return null;
}
