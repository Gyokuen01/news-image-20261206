# News in One Image — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Gyokuen01/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Gyokuen01/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One 1024×1024 newspaper front page summing up 6 December 2026 world news.

## The five stories

1. **Pakistan — Reko Diq mine attack (lead story):** militants stormed the
   copper-gold mine in Balochistan, taking workers hostage including an
   Australian; troops killed the attackers, several hostages died.
2. **Middle East — F-16 down near Hormuz:** a US F-16 crashed near the Strait
   of Hormuz, the pilot was rescued; the US said it struck Iranian
   mine-laying drones.
3. **Ukraine — Russian strikes kill 25:** missiles hit Kyiv and other cities,
   damaging the German embassy; MI6's chief said Russian dead passed 600,000.
4. **US — Fort Hood shooter executed:** Nidal Hasan was executed by firing
   squad, the first US military execution since 1961.
5. **China — tunnel truck fire kills 26:** a truck burned inside a motorway
   tunnel in south-east China.

## How it works

- `render.py` (Python + Pillow, no network) draws the front page
  deterministically: masthead, lead story with pictogram, four more stories
  in a grid, footer. Re-running it produces byte-identical output.
- `main.ts` (Node 22+, standard library only) checks the entry gates
  (≤ 1 MiB, ≤ 1024×1024) and copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Run it

```sh
python3 render.py            # rebuilds entry.png
MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
