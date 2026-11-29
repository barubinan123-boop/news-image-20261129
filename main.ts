// main.ts — entrypoint for make.fun bounty news-image-20261129.
// Copies the finished front-page image (entry.png) to the output directory.
// The image was drawn in this session by tools/draw.py from 34 stories
// verified against primary sources on Sunday 29 November 2026.
// No network access, no dependencies, standard library only.
// The copy is byte-for-byte, so two runs always write identical bytes.
import { copyFileSync, mkdirSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const here = dirname(fileURLToPath(import.meta.url))
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output'
mkdirSync(outDir, { recursive: true })
copyFileSync(join(here, 'entry.png'), join(outDir, 'entry.png'))
console.log('wrote entry.png')
