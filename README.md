# Dissection

Requires Node.js 22+ and Python 3.12 (64-bit).

```bash
cd web
npx --yes pnpm@10 install
npx --yes pnpm@10 run setup
npx --yes pnpm@10 run download:data
npx --yes pnpm@10 run dev
```

Open http://127.0.0.1:5174. ANTs and TensorFlow are not required.
Import GLB files, or OBJ files together with their MTL and textures.

Existing GameBrain data: see `MIGRATION.md` before copying anything.
Private data is browser-specific; Delete all never removes built-in specimens.
