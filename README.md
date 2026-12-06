# News in One Picture — Sunday, 6 December 2026

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Node](https://img.shields.io/badge/Node-22%2B-brightgreen.svg)](https://nodejs.org/)
[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261206-blue.svg)](https://make.fun/c/news-image-20261206)

One image that sums up the world news of **Sunday, 6 December 2026** — a
newspaper front page drawn programmatically, for the
[make.fun competition `news-image-20261206`](https://make.fun/c/news-image-20261206)
($100 shared by the top 50 entries).

## The five stories

| # | Story | Why it leads |
|---|-------|--------------|
| 1 | **Gunmen storm Reko Diq mine; hostages killed** (Pakistan) | Militants attacked the Reko Diq copper-gold mine in Balochistan, seizing hostages including Australians. Troops killed the attackers; several hostages died. |
| 2 | **US jet down near Hormuz** (Middle East) | An F-16 crashed by the Strait of Hormuz; the pilot was rescued. The US said it struck an Iranian mine-laying drone. |
| 3 | **Russian strikes kill 25 in Ukraine** | Missiles battered Kyiv, damaging the German embassy. MI6 put Russian war dead past 600,000. |
| 4 | **US executes Fort Hood gunman** (United States) | Nidal Hasan died by firing squad — the first US military execution since 1961. |
| 5 | **Tunnel truck fire kills 26** (China) | A truck caught fire inside an expressway tunnel in south-east China, killing 26. |

The date is named in the masthead, each story carries its own pictogram,
headline and short summary, so the picture reads on its own — no news feed
needed.

## How it works

- `render.py` draws `entry.png` (1024×1024, ~130 KB) with Pillow from fixed
  layout code — same input, same bytes, every run.
- `main.ts` (Node 22+, standard library only) copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`) and checks it against the
  gate caps (1 MiB, 1024×1024) before copying.

```sh
python3 render.py            # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # run the entry
```

## License

MIT — see [LICENSE](LICENSE).
