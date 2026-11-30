import { chmodSync, copyFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

// Runtime entry: stdlib only. The newspaper PNG is rendered locally by
// render_r4.py and committed as entry.png; this program copies it to /output.
const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(outDir, { recursive: true });
const outFile = join(outDir, 'entry.png');
copyFileSync(join(here, 'entry.png'), outFile);
chmodSync(outFile, 0o644);
