# THE WORLD IN ONE DAY — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Cm11w/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Cm11w/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261205) bounty
"Sum up 5 December's world news in one image".

The front page sums up Saturday 5 December 2026 in a single 1024×1024 image:
thirty verified stories across six continents, six drawn scenes from the day,
a pinned world map, a date check box, and a source plus status chip on every
story. Stories that happened on 3 or 4 December but were first reported or
developed on 5 December carry an honest date chip.

## How it runs

`main.ts` (Node 22, standard library only, no network) verifies the shipped
`entry.png` against the contest limits and copies it byte-for-byte to the
output directory, so two runs always write identical bytes:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`build.py` (Python + Pillow) is the drawing script that rendered
`entry.png` from the verified story list.

## License

MIT — see `LICENSE`.
