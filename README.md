# Code-drawn vs generated blog covers

I re-made the covers of three of my blog posts two ways from the same brief, and timed every run:

- **Code arm:** Claude writes SVG (directly, or a small Python script that emits SVG), rendered to
  PNG with headless Chrome.
- **Bitmap arm:** FLUX.2 klein 4B (6-bit) through the Draw Things CLI, on a 24 GB M5 MacBook Air,
  1536×896, seeds 1–3.

The question came from [Simon Willison's argument](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) that frontier text models now make better
illustrations by writing code than image models make by generating pixels. This repo is a small,
same-brief test of that claim. Run 2026-12-13/14.

## Result in one line

Code won everything the reader has to **read** (text, labels, exact edits). Pixels won everything
the reader only has to **believe** (photos, mood, people). The best single image was still a FLUX
seed.

## Layout

| Folder | Brief | What it tests |
|---|---|---|
| `chalkboard/` | `brief-chalkboard.txt` | Text: two chalkboards headed IMGEN WORKS |
| `chalkboard/edit/` | `brief-shipped.txt` | Editing the heading to SHIPPED, both arms |
| `vitamins/` | `brief-vitamins.txt` | A photographic object |
| `splendor/` | `brief-splendor.txt` | A busy scene with specific details |
| `hybrid/` | | FLUX photo underneath, code-drawn text on top |

Each round has `code/` (SVGs, renders, `seconds.txt`) and `bitmap/` (PNGs, the prompt sidecar
`.txt`, the CLI `.log`, and `timing.txt`). `splendor/code/pass1/` keeps the first code attempt,
whose hands were off-canvas; the fix pass is counted in `seconds.txt`.

## Numbers

| Round | Code | FLUX |
|---|---|---|
| Chalkboard | 48s for 3; heading correct 6/6 | 61–67s each; heading correct 3/6, labels never legible |
| Edit to SHIPPED | 3s, two-line diff | re-prompt 61s: "S+IPPED"/"SHIPPE"; img2img 0.4–1.0: no change; instruction edit 298s: one board, "SHIIPPED" |
| Vitamins | 36s for 3; flat, lid clipped | 60–65s each; all read as photos; receipt text gibberish |
| Splendor | 29s + 10s fix; gems on chips, card rows, point values | 57–63s each; real mood; gems on chips in 1/3, no card rows |

## Limits

- 3 briefs × 3 attempts. One small local image model with 4 sampling steps; larger image models
  render text better.
- Code-arm time is wall clock in a Claude session, not a like-for-like compute cost.
- Nothing was judged blind. `chalkboard/blind.html` exists, but the ranking used was made by the
  same model that drew the code arm, after seeing which arm made each image.
- The vitamins receipt in the code arm reuses real register lines from an earlier post plus one
  invented line (`KS PAPER TWL`).

## Reproduce

`run-bitmap*.sh` call `imgen`, a small local wrapper around `draw-things-cli generate`
(model `flux_2_klein_4b_q6p.ckpt`). Render any SVG with:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars \
  --window-size=1536,896 --screenshot=out.png "file://$PWD/attempt1.svg"
```

The hybrid cover needs `--allow-file-access-from-files` because it references the FLUX PNG.
