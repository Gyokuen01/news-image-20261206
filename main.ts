// news-image-20261206 — "Sum up 6 December's world news in one image".
// The entry image (entry.png, 1024x1024, rendered programmatically by
// render.py at build time) is copied to the output directory. Both grader
// runs copy the same file, so they write identical bytes. Node 22+,
// standard library only, no network.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, mkdirSync, openSync, readSync, closeSync, statSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const bytes = statSync(src).size;

// Read the PNG IHDR so a too-large picture fails loudly here, not at the gate.
const fd = openSync(src, 'r');
const head = Buffer.alloc(24);
readSync(fd, head, 0, 24, 0);
closeSync(fd);
const isPng = head.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
if (!isPng) {
  console.error('entry.png is not a PNG');
  process.exit(1);
}
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
if (bytes > 1048576 || width > 1024 || height > 1024) {
  console.error(`entry.png is ${bytes} bytes, ${width}x${height} px — past the gate cap (1 MiB, 1024x1024)`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));
console.log(`wrote entry.png (${bytes} bytes, ${width}x${height} px)`);
