# I Was Reading All Morning

One square picture for the make.fun bounty "The Cat Clearly Did Not
Knock Over That Mug": a grey tabby sits bolt upright holding a
newspaper upside down, wide innocent eyes peeking over the top,
while a bright orange coffee mug lies knocked over beside her with
the coffee still spreading across the counter.

- `source.webp` — the generated artwork, made at build time.
- `render.py` — build-time only; normalises the artwork into the
  finished 1024x1024 `entry.png` inside the 1 MiB gate.
- `main.py` — the entry program. Standard library only; copies the
  finished `entry.png` to `/output/entry.png` at grading time.
