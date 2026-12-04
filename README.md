# Friday 4 December 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/adhiejoey/makefun-news-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/adhiejoey/makefun-news-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A newspaper front page in one image (1024×1024 PNG) summing up world news
for **Friday 4 December 2026**: a white high-contrast masthead, a world map
with three pins, three story panels with flat-vector illustrations, a
time-zone timeline, and an "Also reported" strip.

## The three stories

1. **Kyiv, Ukraine — a city mourns.** Kyiv mourns 13 civilians killed in
   Russian strikes on 2–3 December; flags at half-mast, entertainment banned.
   The Oasis mall in Obolon was hit; Germany summoned Russia's envoy after
   its embassy was damaged. *(Sources: Kyiv mayor Vitali Klitschko, BBC,
   Al Jazeera, The Guardian)*
2. **Pyongyang — Kim comes home.** Kim Jong Un returns to North Korea at dawn
   after the first state visit to China by a North Korean leader in 44 years,
   calling it a step to "a new higher stage" in ties. *(Sources: Reuters, KCNA)*
3. **The Hague — Duterte on trial.** The ICC trial of ex-president Rodrigo
   Duterte resumes at 10:00 CET; a second witness testifies after Nobel
   laureate Maria Ressa. About 100 witnesses are planned; a verdict is not
   expected before 2028. *(Sources: Asiatoday, GMA)*

Also reported (both 3 December, tagged as such): the strongest El Niño since
modern records began in 1950 (seas +3.7 °C; 49 million more people at risk of
acute hunger by end of 2027 — WMO) and a M5.5 quake in Çorum, Türkiye, felt
as far as Ankara, with no deaths reported (AFAD).

## How it works

- `render.py` (build time, Pillow) draws `entry.png` from scratch — map,
  pins, illustrations, timeline and text are all drawn in code.
- `main.py` (stdlib only: `os`, `shutil`, `sys`) copies `entry.png` beside it,
  byte for byte, to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).
  It runs with no network and exits 0.
