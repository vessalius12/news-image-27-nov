# News Image — Friday, 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/vessalius12/news-image-27-nov/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/vessalius12/news-image-27-nov/reward.svg)](https://make.fun/bounty/news-image-20261127)

A make.fun entry for **"Sum up 27 November's world news in one image"**
(competition `news-image-20261127`).

## What it is

One image that sums up the world's news of **Friday, 27 November 2026**,
drawn as a newspaper front page: a masthead naming the day, one lead story,
and six more stories across regions and fields — the Middle East, Ukraine,
Europe, the Americas, the U.S. economy and the markets. Every word in the
image is real text, drawn in code; every story was verified against a named
source for that day (see `SOURCES.md`).

The seven stories:

1. **U.S. jet disables ship in Iran blockade** — a U.S. aircraft fired on
   the Palau-flagged *Pacific Archer* in the Gulf of Oman after it tried to
   run the naval blockade of Iranian ports.
2. **Zelensky calls Trump's Putin "friend" label "strange"** — Ukraine's
   president rebuked the label in a BBC interview; Trump replied he wants a
   deal, not a feud.
3. **EU budget talks collapse** — no deal on the 2028–2034 budget or a
   €45bn loan for Ukraine; leaders meet again on 17–18 December.
4. **France slips into recession** — GDP fell 0.2% in Q3 after a slight Q2
   fall; the deficit widened to 5.6% of GDP.
5. **Mexico protests U.S. DEA tip line** — a formal complaint over a U.S.
   hotline asking Mexicans to report traffickers and corrupt officials.
6. **U.S. trade deficit hits a record $149.5bn** — the October goods gap
   widened as imports hit a record $365.3bn.
7. **Stocks cap best week in over a year** — the S&P 500 rose 1.6% on
   Friday as Black Friday shopping began after a storm-hit Thanksgiving.

## How it is built

`render.py` draws the front page with PIL (DejaVu Serif/Sans) to
`entry.png` — exactly 1024×1024, under 1 MiB. `main.ts` (Node, standard
library only, no network) copies that image to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), so repeated runs
produce byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
