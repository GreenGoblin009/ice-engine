# Stamkos rules backtest (2026-12-26)
Last season + this season; each game uses only games before it. No prices in history, so this is hit rate vs baseline.
Baseline = last-60-game rate shrunk toward the league rate. diff = actual minus baseline (points); z of 2+ is unlikely luck.

## Points
| rule | n | actual % | baseline % | diff | z | last season | this season |
|---|---|---|---|---|---|---|---|
| A. perfect look (venue + all but one view) | 3726 | 63.1 | 62.6 | +0.5 | +0.7 | -0.4 (z-0.4) n=1868 | +1.4 (z+1.3) n=1858 |
| B. A + missed last game | 1271 | 61.7 | 61.1 | +0.6 | +0.4 | +1.5 (z+0.8) n=628 | -0.2 (z-0.1) n=643 |
| C. A + last-game rule for this stat | 3708 | 63.1 | 62.6 | +0.5 | +0.6 | -0.4 (z-0.4) n=1868 | +1.4 (z+1.2) n=1840 |
| D. C + shot attempts decent (L4 vs L10) | 2530 | 63.2 | 62.7 | +0.5 | +0.6 | -0.1 (z-0.0) n=1282 | +1.1 (z+0.8) n=1248 |
| E. C + perfect in every view | 2485 | 64.3 | 63.7 | +0.6 | +0.7 | +0.1 (z+0.1) n=1690 | +1.8 (z+1.1) n=795 |
| F. C + at his cap (misses now >= cap-1, 'due') | 583 | 62.6 | 62.3 | +0.3 | +0.1 | +2.0 (z+0.7) n=310 | -1.6 (z-0.6) n=273 |
| G. F + shot attempts decent | 395 | 62.3 | 62.3 | -0.0 | -0.0 | +1.6 (z+0.5) n=212 | -2.0 (z-0.5) n=183 |
| Not a match (control) | 36967 | 35.1 | 35.0 | +0.1 | +0.4 | +0.3 (z+1.1) n=20294 | -0.2 (z-0.5) n=16673 |

Rule D: 2530 player-games over 187 days, about 13.5 a day.

## Assists
| rule | n | actual % | baseline % | diff | z | last season | this season |
|---|---|---|---|---|---|---|---|
| A. perfect look (venue + all but one view) | 2023 | 47.5 | 46.5 | +1.0 | +0.9 | -0.6 (z-0.4) n=887 | +2.2 (z+1.5) n=1136 |
| B. A + missed last game | 1075 | 47.6 | 44.4 | +3.2 | +2.2 | +2.1 (z+0.9) n=481 | +4.1 (z+2.1) n=594 |
| C. A + last-game rule for this stat | 1649 | 49.4 | 47.8 | +1.6 | +1.3 | +0.1 (z+0.0) n=742 | +2.8 (z+1.7) n=907 |
| D. C + shot attempts decent (L4 vs L10) | 1068 | 49.7 | 47.8 | +1.9 | +1.3 | -0.6 (z-0.3) n=493 | +4.1 (z+2.0) n=575 |
| E. C + perfect in every view | 849 | 50.4 | 48.9 | +1.5 | +0.9 | +0.3 (z+0.2) n=567 | +3.9 (z+1.3) n=282 |
| F. C + at his cap (misses now >= cap-1, 'due') | 384 | 49.0 | 45.0 | +4.0 | +1.6 | +1.7 (z+0.5) n=176 | +6.0 (z+1.8) n=208 |
| G. F + shot attempts decent | 240 | 50.4 | 45.0 | +5.4 | +1.7 | +1.7 (z+0.4) n=111 | +8.6 (z+2.0) n=129 |
| Not a match (control) | 37226 | 25.7 | 25.6 | +0.1 | +0.3 | +0.2 (z+0.5) n=20482 | -0.0 (z-0.1) n=16744 |

Rule D: 1068 player-games over 175 days, about 6.1 a day.

## Goals
| rule | n | actual % | baseline % | diff | z | last season | this season |
|---|---|---|---|---|---|---|---|
| A. perfect look (venue + all but one view) | 889 | 31.2 | 34.2 | -3.0 | -1.9 | -4.0 (z-1.7) n=407 | -2.2 (z-1.0) n=482 |
| B. A + missed last game | 603 | 31.3 | 33.7 | -2.4 | -1.2 | -2.2 (z-0.8) n=284 | -2.5 (z-1.0) n=319 |
| C. A + last-game rule for this stat | 603 | 31.3 | 33.7 | -2.4 | -1.2 | -2.2 (z-0.8) n=284 | -2.5 (z-1.0) n=319 |
| D. C + shot attempts decent (L4 vs L10) | 393 | 31.8 | 34.0 | -2.2 | -0.9 | -2.2 (z-0.6) n=181 | -2.3 (z-0.7) n=212 |
| E. C + perfect in every view | 334 | 33.5 | 34.9 | -1.3 | -0.5 | -1.7 (z-0.6) n=248 | -0.4 (z-0.1) n=86 |
| F. C + at his cap (misses now >= cap-1, 'due') | 199 | 34.2 | 33.8 | +0.3 | +0.1 | +7.2 (z+1.5) n=94 | -5.8 (z-1.3) n=105 |
| G. F + shot attempts decent | 121 | 34.7 | 34.8 | -0.0 | -0.0 | +6.1 (z+1.0) n=55 | -5.2 (z-0.9) n=66 |
| Not a match (control) | 29584 | 19.7 | 19.8 | -0.1 | -0.5 | +0.2 (z+0.7) n=15906 | -0.5 (z-1.4) n=13678 |

Rule D: 393 player-games over 144 days, about 2.7 a day.

