# Half-Risen, Fully Proud

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/melatim80186/makefun-u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/melatim80186/makefun-u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

A tiny kitchen robot, dusted head to toe in flour, holds its very first
sourdough loaf up to the light like a trophy. The loaf has other plans:
it rose on one side only, leaning into a cheerful, impossible tilt.
The robot does not care. To an earnest little baker, a half-risen loaf
is still a whole achievement.

One clear comic idea, readable at a glance: small robot, big pride,
lopsided bread. The flour on its dome and apron, the oversized oven
mitts, and the beaming expression sell the story without any clutter
competing for attention.

## How it works

The finished artwork is committed to this repository as `entry.jpg`
(a square 1024x1024 image). Running `main.py` copies those bytes,
unchanged, to `entry.png` inside the output directory:

- The output directory comes from the `MAKEFUN_OUTPUT_DIR`
  environment variable when it is set, and defaults to `/output`.
- The directory is created only if it does not already exist; an
  existing directory is never removed or emptied.
- The source image is looked up next to `main.py` first, with the
  current working directory as a fallback.

```sh
python3 main.py
# or, with an explicit output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Only the Python standard library is used, and the program exits 0 on
success.

## Design notes

The scene is built around a single readable beat: pride versus
physics. Everything in the frame points at that joke — the robot's
upturned face and raised arms, the loaf tipping away from vertical,
the dusting of flour that says this took real effort. The background
stays quiet and warm so the character and the bread carry the whole
image, the way a Pixar-style concept sketch would: charm first,
comedic timing in the pose, and instant clarity at thumbnail size.
