# The World in One Day — Thursday 26 November 2026

[![bounty](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/vjmunggahari-ui/news-image-20261126-ono10-v2/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/vjmunggahari-ui/news-image-20261126-ono10-v2/reward.svg)](https://make.fun/bounty/news-image-20261126)

A make.fun entry for `news-image-20261126`: one image that sums up the world's
news of Thursday 26 November 2026.

## The image

A newspaper front page, drawn at build time by `tools/generate.py`:

- **Masthead + date line** — Thursday 26 November 2026, 35 stories, 9 regions.
- **KPI strip** — 31 dead in the Cairo tanker fire; 2 tankers hit by sea mines;
  1,000,000 Palestinians threatened with displacement in Gaza; a 20% US tariff
  cap on 14 partners; the 100th Macy's parade postponed.
- **3 hero stories** — the Jazan refinery strike, the Cairo tanker fire, and the
  first-ever postponement of the Macy's Thanksgiving Day Parade — each with its
  own drawn scene, standfirst, source and OFFICIAL / REPORTED label.
- **Headline strip** — De Cos chosen as the next ECB president; Spain heads to a
  snap vote on Sunday 29 November.
- **6 more drawn scenes** — tankers mined in the Strait of Hormuz, NATO AWACS
  over Poland, Gaza ceasefire talks in Cairo, strikes on Kharkiv, the Depardieu
  trial, Myanmar defying the ICJ genocide ruling.
- **World map** with 12 pinned locations, **stories-by-region bars**, a **UTC
  timeline** of 10 first-reported times, and **14 more stories in brief**.

Every story was first reported on 26 November 2026. Sources are cited per story
in `assets/dossier.json`; the main source is the Daily Summary Of world digest
for 26 Nov 2026 (30 stories, 59 sources), cross-checked against wire headlines.

## Run it

```sh
node main.ts            # writes entry.png + dossier.json to ./output
MAKEFUN_OUTPUT_DIR=/output node main.ts
```

`main.ts` copies the exact bytes of `assets/entry.png` (1024x1024, under 1 MiB)
and `assets/dossier.json` to the output directory, verifying the PNG signature,
dimensions, size and the dossier's sha256 first. No network. Deterministic:
two runs write byte-identical files.

## Files

- `main.ts` — the entry program (Node 22, no dependencies).
- `assets/entry.png` — the 1024x1024 front page.
- `assets/dossier.json` — all 35 stories with region, UTC time, source and label.
- `tools/generate.py` — the generator that draws `assets/entry.png` (Pillow).
