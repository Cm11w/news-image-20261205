# THE WORLD IN ONE DAY — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Cm11w/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Cm11w/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261205) bounty
"Sum up 5 December's world news in one image" (revision r2).

The front page sums up Saturday 5 December 2026 in a single 1024×1024 image:
twenty-seven verified stories across six continents, eleven drawn scene
cards with a WHY IT MATTERS line on the three heroes, a UTC timeline, a
numbers strip, a pinned world map, sixteen sourced briefs, and a DATE CHECK
footer naming the 3–4 December items deliberately left out. Every story
happened or was first reported on Saturday 5 December 2026; scenes are
drawn illustrations, not photos.

## How it runs

`main.ts` (Node 22, standard library only, no network) verifies the shipped
`entry.png` against the contest limits and copies it byte-for-byte to the
output directory, so two runs always write identical bytes:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`work/build_r2.py` (Python + Pillow) is the drawing script that rendered
`entry.png` from the verified story list. The study of the live top 10 that
drove this revision is in `study-top10-r2.md`; story verification notes are
in `work/verified-stories-r2.md`.

## License

MIT — see `LICENSE`.
