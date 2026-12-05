// THE WORLD IN ONE DAY — Saturday, 5 December 2026 (revision r2).
//
// Entry program for make.fun bounty news-image-20261205. The front page is
// drawn ahead of time by work/build_r2.py (Python + Pillow) and shipped in
// this repository as entry.png: twenty-seven verified stories from Saturday
// 5 December 2026 across six continents — eleven scene cards with a
// WHY IT MATTERS line on the three heroes, a UTC timeline, a numbers strip,
// a pinned world map, sixteen sourced briefs, and a DATE CHECK footer that
// names the 3–4 December items deliberately left out.
//
// This program (Node 22, standard library only, no network) checks the
// shipped image against the contest limits and copies it byte-for-byte to
// the output directory, so two runs always write identical bytes:
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

// The front page this entry stands behind, pinned by digest so a swapped
// or corrupted image can never be submitted by accident. Revision r2
// rebuilt the page in the live top-10 architecture after the first entry
// ranked 7,576 of 8,716: giant date masthead, scene cards, DATE CHECK
// footer. The digest below pins that revised page.
const PINNED_SHA256 = '3190a2631cf0b85314a496d37157b7b037605c49a0a4706e96554141f12c8479';
const SIZE_LIMIT_BYTES = 1048576; // contest cap: 1 MiB
const PAGE_WIDTH = 1024;
const PAGE_HEIGHT = 1024;

function refuse(reason: string): never {
  console.error(`entry refused: ${reason}`);
  process.exit(1);
}

const imagePath = fileURLToPath(new URL('./entry.png', import.meta.url));
const page: Buffer = readFileSync(imagePath);

if (page.length > SIZE_LIMIT_BYTES) {
  refuse(`entry.png weighs ${page.length} bytes, over the ${SIZE_LIMIT_BYTES} byte cap`);
}

const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < pngMagic.length; i++) {
  if (page[i] !== pngMagic[i]) refuse('entry.png does not open with the PNG signature');
}

if (page.length < 33 || page.toString('ascii', 12, 16) !== 'IHDR') {
  refuse('entry.png is missing its IHDR chunk');
}
const width = page.readUInt32BE(16);
const height = page.readUInt32BE(20);
if (width !== PAGE_WIDTH || height !== PAGE_HEIGHT) {
  refuse(`entry.png measures ${width}x${height}, the page must be ${PAGE_WIDTH}x${PAGE_HEIGHT}`);
}

const digest = createHash('sha256').update(page).digest('hex');
if (digest !== PINNED_SHA256) {
  refuse(`entry.png sha256 ${digest} is not the pinned front page`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, 'entry.png'), page);
console.log(`wrote ${join(outDir, 'entry.png')} (${page.length} bytes, sha256 ${digest})`);
