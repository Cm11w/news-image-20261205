# THE WORLD IN ONE DAY — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Cm11w/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Cm11w/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261205) bounty
"Sum up 5 December's world news in one image" (revision r4).

The front page sums up Saturday 5 December 2026 in a single 1024×1024 image:
thirty-four stories across six continents and space, thirteen drawn scenes,
a UTC timeline of the day, a numbers strip, a pinned world map, a 21-story
also list, and a source plus status chip on every story. Outcomes are
reported as they ended: the Reko Diq siege over with eight hostages dead,
Fort Hood's gunman executed, Gambia counting its marble votes, China's
Tianwen-2 lifting asteroid samples at 03:59 UTC. Where the reporting itself
is disputed, the page says so: the Sudan drone toll is shown as 23–35. A
date check strip openly excludes the F-16 crash, the Fujian tunnel fire and
the US payrolls release as 4 December events.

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
