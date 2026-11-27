// Entry program for news-image-20261126 v3.
// Copies the pre-drawn front page (entry.png, built by draw.py) to the
// output directory the harness names, after checking it is really a
// PNG/JPEG and within the 1 MiB cap. Node standard library only.
import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });

const src = join(import.meta.dirname, "entry.png");
if (!existsSync(src)) {
  console.error("entry.png is missing from the repository");
  process.exit(1);
}
const buf = readFileSync(src);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const jpgMagic = Buffer.from([0xff, 0xd8, 0xff]);
const isPng = buf.subarray(0, 8).equals(pngMagic);
const isJpg = buf.subarray(0, 3).equals(jpgMagic);
if (!isPng && !isJpg) {
  console.error("entry.png is not a PNG or JPEG (bad magic bytes)");
  process.exit(1);
}
if (buf.length > 1048576) {
  console.error(`entry.png is ${buf.length} bytes, over the 1 MiB cap`);
  process.exit(1);
}
copyFileSync(src, join(outDir, "entry.png"));
console.log(`wrote entry.png (${buf.length} bytes, ${isPng ? "PNG" : "JPEG"})`);
