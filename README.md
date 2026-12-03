# one-pound-banana-cake

[![make.fun · u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/museweilejing923/one-pound-banana-cake/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/museweilejing923/one-pound-banana-cake/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

The entry:

> One-Pound Banana Cake. Beat 1 lb (454 g) soft butter with 1 lb (454 g) sugar for 3 minutes until pale and fluffy. Beat in 1 lb (454 g) eggs, about 8, one at a time. Mash 1 lb (454 g) very ripe bananas, black-speckled and fragrant, and fold in. Fold in 1 lb (454 g) plain flour with 1 tsp baking powder and a pinch of salt until just mixed. Scrape into a lined 23 cm loaf tin, smooth the top, and bake at 170°C (340°F) for 60–70 minutes until deep golden, risen, and a skewer comes out clean. Cool 15 minutes in the tin. The crumb is dense, moist and darkly caramel-sweet, banana bread's richer cousin. Variations: fold in 100 g toasted walnuts; or swirl 2 tbsp Nutella through the batter. Tips: ripe bananas keep the crumb moist; room-temperature eggs stop curdling and help an even rise; rest the batter 10 minutes so the banana flavour blooms.

845 characters, limit 1000.

This recipe wins on completeness first: all five pounds are present — butter, sugar, eggs, very ripe bananas and flour — each given in pounds and grams, with ordered mixing steps, a lined 23 cm loaf tin, a 170°C bake for 60–70 minutes and a skewer-clean doneness sign a first-time baker can follow without guessing. The cake is easy to imagine eating — dense, moist and darkly caramel-sweet — while the two variations (toasted walnuts, a Nutella swirl) stay genuinely different from the base, and the three tips each cover a named job: ripe bananas for moisture, room-temperature eggs for an even rise, and a short batter rest so the banana flavour blooms.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the recipe as one constant built from readable string parts. Two validator functions check the text before anything is written: its shape (non-blank, at most 1000 characters, no control characters, cleanly UTF-8 encodable) and its required marks (all five "1 lb (454 g)" amounts, the 170-degree bake, the Variations and Tips sections, and a closing period). The first failure prints its reason to stderr and stops with exit code 1, so a rejected recipe never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 1000 characters, no control characters, encodable as UTF-8
- `validate_marks` — keeps "1 lb (454 g) soft butter", "1 lb (454 g) sugar", "1 lb (454 g) eggs", "1 lb (454 g) very ripe bananas", "1 lb (454 g) plain flour", "170", "Variations:" and "Tips:", and ends with a full stop
