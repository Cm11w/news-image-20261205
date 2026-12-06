// THE WORLD IN ONE DAY — Saturday, 5 December 2026 (revision r4).
//
// Entry program for make.fun bounty news-image-20261205. The front page is
// drawn ahead of time with Python + Pillow (build.py) and shipped in this
// repository as entry.png: thirty-four stories from Saturday 5 December
// 2026 across six continents and space. Three lead stories (Ukraine, the
// Reko Diq siege, the Fort Hood execution), ten illustrated cards, a
// pinned world map, a UTC timeline of the day, a numbers strip, a
// 21-story also list, and a date check that openly excludes the F-16
// crash, the Fujian tunnel fire and the US payrolls release as 4 December
// events. Every story carries its source and a status chip (CONFIRMED,
// OFFICIAL, REPORTED or CLAIM); the Sudan drone toll is shown as the
// disputed 23–35 range the reporting supports.
//
// This program (Node 22, standard library only, no network) verifies the
// shipped image against the contest limits and copies it byte-for-byte to
// the output directory, so two runs always write identical bytes:
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

// The exact front page this revision stands behind, pinned by digest so a
// swapped or corrupted image can never be submitted by accident.
const PINNED_SHA256 = '1b0ba1532331d821de7bc057d04bd34ef17d9747f9db61cc51e44394651d36bb';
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
