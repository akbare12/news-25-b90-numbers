# The World in One Page — 25 November 2026

[![News Image 20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b90-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b90-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One 1024×1024 image summing up world news on **Wednesday, November 25, 2026** —
50 stories: 3 heroes, 10 cards, 37 more in ALSO, a 13-pin world map, and a
numbers strip. Every card carries a certainty mark (C = confirmed,
R = reported, CL = claim) and a numeric badge measured to sit fully inside
its card — re-built after build #1 failed its zoom check because badges were
clipped at the card edges ("31 DEA", "76 FR", "9 DEA"). This build asserts
programmatically that all 49 badges/pins sit inside their containers.

## Heroes

1. **Trump hits 14 trade partners with new tariffs** — China 20%, EU 15%.
2. **Kospi crashes 6.2%** — Samsung −9.9%, SK Hynix −11.1%, circuit breaker trips.
3. **Shenzhou-24** — first foreign astronaut (Pakistan's Muhammad Zeeshan Ali, 40)
   boards China's Tiangong station.

## Cards

Gaza (4 dead) · Cairo fuel-tanker fire (31 dead) · Cartagena hostages freed (76) ·
Australia–Solomon Islands pact ($740M) · Iowa explosives blast (9,500 lbs) ·
Abrego Garcia lands in Spain (90 days) · Macy's 100th parade delayed ·
Bogor gold mine flood (9 dead, 17 trapped) · US GDP +4.3% · Sudan strikes (19 dead, reported).

## Date check

Stories that are NOT 25 November are kept out of the news and listed only in
the DATE CHECK line: Huawei verdict 24 Nov, PIF Tower attack 24 Nov,
Sudan strikes 24 Nov, Nvidia CEO reinstated 23 Nov. The head of Hamas
internal security is a 25 November story (Col. Mohammad Abuelouf, Gaza) and
appears as a card, never in the LEFT OUT line.

## Sources

Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au.

## How it is built

`gen.py` (Pillow, build time only) renders `entry.png`. `main.py` is stdlib
only and copies `entry.png` into `MAKEFUN_OUTPUT_DIR` — the grader runs with
no third-party packages installed.

```sh
python3 gen.py          # renders entry.png (1024x1024)
python3 main.py         # copies entry.png to ./out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
