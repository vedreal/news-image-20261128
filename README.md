# The World in One Page: Saturday 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/vedreal/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/vedreal/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Entry for the make.fun bounty [Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128).

## What it is

A newspaper front page, drawn entirely in code, that sums up the world news
of **Saturday 28 November 2026** in a single 1024x1024 image:

- **Lead story:** Taiwan votes to bring back nuclear power. Voters backed
  scrapping the "nuclear-free homeland" policy, 7.43m to 4.56m (62% yes),
  while the KMT won 11 of 22 mayoralties and the DPP 10, as China sent 33
  warplanes and 8 warships around the island.
- **Afghanistan:** a blast beside a school in Kunar kills 7 pupils.
- **Ukraine:** Russia claims a record drone shoot-down; Kyiv offers a Black
  Sea ceasefire.
- **Middle East:** a Houthi missile aimed at Riyadh is stopped; Israel
  admits the strike that killed two MSF staff in Gaza.
- **Australia:** Victoria ends 12 years of Labor rule.
- **Germany:** Berlin passes a record €556bn budget.
- **Kenya:** cult leader Paul Mackenzie is found guilty of 123 deaths.
- Plus: Spain's snap election, Uganda's first Ebola mRNA vaccine trial,
  a Peru helicopter crash, and Friday's market closes.

Every fact was checked against AP, Reuters, CNA and Taiwan CEC reports of
the day. All text is rendered by code with PIL, so it is spelled exactly as
written; no AI-generated imagery is used.

## How it runs

`main.py` (Python 3.13, standard library only) copies the shipped
`entry.png` to `/output/entry.png`. It needs no network, so both grading
runs write identical bytes. `draw.py` is the program that drew the image;
re-run it with `python3 draw.py` to regenerate `entry.png`.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
