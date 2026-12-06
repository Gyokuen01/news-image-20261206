// news-image-20261206 — copy the rendered front page to the output dir.
//
// The image itself is rendered by render.py (Pillow, deterministic).
// This program only checks the entry gates and copies the file:
//   - entry.png must exist next to this script
//   - at most 1 MiB, at most 1024x1024 pixels
// Output: $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png)

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const OUT = join(OUT_DIR, "entry.png");

const MAX_BYTES = 1024 * 1024;
const MAX_DIM = 1024;

function pngSize(buf) {
  if (buf.length < 24 || buf.readUInt32BE(0) !== 0x89504e47) {
    throw new Error("entry.png is not a PNG file");
  }
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  return { width, height };
}

const data = readFileSync(SRC);
const size = statSync(SRC).size;
if (size > MAX_BYTES) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB limit`);
}
const { width, height } = pngSize(data);
if (width > MAX_DIM || height > MAX_DIM) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, OUT);
console.log(`copied entry.png (${width}x${height}, ${size} bytes) to ${OUT}`);
