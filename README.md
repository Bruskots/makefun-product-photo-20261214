# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Bruskots/makefun-product-photo-20261214/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Bruskots/makefun-product-photo-20261214/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable fill-in AI image prompt formula that turns any small product into a studio-quality e-commerce photo, plus one filled example (a matte sage stoneware mug). Every photographic decision is locked as a labelled slot — product, surface, background, lighting, camera angle, lens and style — with sensible defaults inside each slot, so a seller swaps one or two words and pastes it into an image tool. Guardrails (true colours, crisp label, sharp throughout, square crop, soft shadow, no hands/props/reflections/distorted text) keep the result catalogue-ready.

## Run

```sh
python3 main.py
```

Writes the formula + example (under 120 words, under 780 characters) to `/output/entry.txt` and prints it with its character/word count.
