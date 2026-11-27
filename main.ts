// main.ts — news-image-20261126 v2 entry program (Node 22+, no dependencies).
// Writes entry.png + dossier.json to MAKEFUN_OUTPUT_DIR (or ./output locally).
// The image is drawn at build time by tools/generate.py from 35 real,
// source-cited stories of Thursday 26 November 2026 and stored in assets/.
// This program only copies those exact bytes: deterministic, no network,
// byte-identical on every run.
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root: string = dirname(fileURLToPath(import.meta.url));
const outDir: string = process.env.MAKEFUN_OUTPUT_DIR || join(root, "output");

async function main(): Promise<void> {
  const pngPath: string = join(root, "assets", "entry.png");
  const dossierPath: string = join(root, "assets", "dossier.json");
  const png: Buffer = await readFile(pngPath);
  const dossierText: string = await readFile(dossierPath, "utf8");
  const dossier = JSON.parse(dossierText) as {
    entry_png_sha256: string;
    entry_png_bytes: number;
    stories_total: number;
  };

  if (png.length > 1048576) {
    throw new Error("entry.png is " + png.length + " bytes, over the 1 MiB limit");
  }
  if (png[0] !== 0x89 || png[1] !== 0x50 || png[2] !== 0x4e || png[3] !== 0x47) {
    throw new Error("entry.png does not start with the PNG signature");
  }
  const width: number = png.readUInt32BE(16);
  const height: number = png.readUInt32BE(20);
  if (width !== 1024 || height !== 1024) {
    throw new Error("entry.png is " + width + "x" + height + ", expected 1024x1024");
  }
  const sha: string = createHash("sha256").update(png).digest("hex");
  if (sha !== dossier.entry_png_sha256) {
    throw new Error("dossier sha256 does not match entry.png");
  }
  if (png.length !== dossier.entry_png_bytes) {
    throw new Error("dossier byte count does not match entry.png");
  }
  if (dossier.stories_total !== 35) {
    throw new Error("dossier stories_total is not 35");
  }

  await mkdir(outDir, { recursive: true });
  await writeFile(join(outDir, "entry.png"), png);
  await writeFile(join(outDir, "dossier.json"), dossierText);

  // Read-back self-check: what landed on disk must be exactly what we read.
  const backPng: Buffer = await readFile(join(outDir, "entry.png"));
  const backDos: string = await readFile(join(outDir, "dossier.json"), "utf8");
  if (!backPng.equals(png)) {
    throw new Error("read-back mismatch: entry.png on disk differs from source");
  }
  if (backDos !== dossierText) {
    throw new Error("read-back mismatch: dossier.json on disk differs from source");
  }
  const backSha: string = createHash("sha256").update(backPng).digest("hex");
  if (backSha !== sha) {
    throw new Error("read-back mismatch: entry.png sha256 changed on disk");
  }
  console.log("self-check: read-back OK");
  console.log("entry.png sha256=" + sha + " bytes=" + png.length);
  console.log("wrote " + join(outDir, "entry.png"));
  console.log("wrote " + join(outDir, "dossier.json"));
}

main().catch((err: unknown) => {
  console.error(err instanceof Error ? err.message : String(err));
  process.exit(1);
});
