# Ice Engine method backtest (2026-12-22)
The user's five-check method on last season + this season. Each game uses only games before it.
Checks: 1 pattern ALL; 2 pattern venue; 3 shot attempts; 4 line (ice-time proxy); 5 ice time holding.
Baseline = last-60-game rate shrunk toward the league rate. Diff = actual minus baseline, in points; z of 2+ is unlikely luck.
Line position is an ice-time proxy (past lineups are not saved). Power-play time is not used here.

## Points

### checks passed (of 5)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| 0 | 10907 | 22.6 | 25.9 | -3.3 | -8.1 | -4.1 (-7.5), n=6393 | -2.3 (-3.6), n=4514 |
| 1 | 13482 | 28.1 | 28.5 | -0.3 | -0.9 | -0.3 (-0.6), n=7795 | -0.4 (-0.6), n=5687 |
| 2 | 7546 | 38.3 | 37.0 | +1.2 | +2.2 | +1.5 (+2.2), n=4617 | +0.7 (+0.8), n=2929 |
| 3 | 6041 | 46.6 | 46.2 | +0.4 | +0.6 | +1.3 (+1.6), n=3735 | -1.1 (-1.1), n=2306 |
| 4 | 6163 | 56.8 | 53.9 | +3.0 | +4.8 | +3.6 (+4.5), n=3748 | +2.0 (+2.0), n=2415 |
| 5 | 3418 | 60.4 | 57.1 | +3.4 | +4.1 | +1.8 (+1.8), n=2215 | +6.2 (+4.4), n=1203 |

### each check alone: pattern ALL
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 33964 | 29.8 | 30.3 | -0.5 | -2.0 | -0.5 (-1.5), n=20202 | -0.5 (-1.3), n=13762 |
| pass | 13593 | 54.4 | 53.2 | +1.2 | +2.9 | +1.2 (+2.3), n=8301 | +1.2 (+1.8), n=5292 |

### each check alone: pattern venue
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 31414 | 29.4 | 29.8 | -0.4 | -1.6 | -0.5 (-1.4), n=18739 | -0.3 (-0.7), n=12675 |
| pass | 16143 | 51.4 | 50.6 | +0.8 | +2.1 | +1.0 (+2.0), n=9764 | +0.5 (+0.8), n=6379 |

### each check alone: shot attempts
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 35867 | 31.4 | 32.4 | -1.0 | -4.4 | -1.1 (-3.5), n=20985 | -1.0 (-2.6), n=14882 |
| pass | 11690 | 53.6 | 50.4 | +3.2 | +7.2 | +3.2 (+5.8), n=7518 | +3.2 (+4.3), n=4172 |

### each check alone: line (ice-time proxy)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 24224 | 25.8 | 27.7 | -1.9 | -6.7 | -2.4 (-6.5), n=13873 | -1.1 (-2.7), n=10351 |
| pass | 23333 | 48.3 | 46.3 | +2.0 | +6.2 | +2.4 (+6.0), n=14630 | +1.3 (+2.5), n=8703 |

### each check alone: ice time holding
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 23877 | 35.2 | 36.8 | -1.6 | -5.3 | -1.4 (-3.6), n=14415 | -1.9 (-4.0), n=9462 |
| pass | 23680 | 38.5 | 36.9 | +1.6 | +5.4 | +1.5 (+3.8), n=14088 | +1.8 (+3.9), n=9592 |

### patterns + attempts (checks 1-3)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| all three | 6654 | 60.1 | 57.1 | +3.0 | +5.0 | +2.5 (+3.3), n=4255 | +3.9 (+3.9), n=2399 |

### FOUR OR MORE
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| 4+ | 9581 | 58.1 | 55.0 | +3.1 | +6.3 | +3.0 (+4.7), n=5963 | +3.4 (+4.2), n=3618 |

### ALL FIVE
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| all five | 3418 | 60.4 | 57.1 | +3.4 | +4.1 | +1.8 (+1.8), n=2215 | +6.2 (+4.4), n=1203 |

### attempts + line + ice time (checks 3-5)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| all three | 5550 | 56.2 | 51.7 | +4.6 | +7.0 | +3.9 (+4.8), n=3585 | +5.8 (+5.3), n=1965 |

All five pass: 3418 player-games over 209 game days, about 16.4 a day.

## Assists

### checks passed (of 5)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| 0 | 11125 | 15.6 | 18.0 | -2.4 | -6.7 | -3.1 (-6.6), n=6495 | -1.4 (-2.5), n=4630 |
| 1 | 14180 | 19.7 | 20.0 | -0.2 | -0.7 | -0.3 (-0.6), n=8234 | -0.2 (-0.4), n=5946 |
| 2 | 8595 | 27.4 | 26.3 | +1.1 | +2.4 | +1.9 (+3.1), n=5265 | -0.1 (-0.1), n=3330 |
| 3 | 6253 | 33.8 | 32.8 | +1.0 | +1.7 | +1.6 (+2.1), n=3905 | +0.1 (+0.1), n=2348 |
| 4 | 4892 | 42.2 | 40.1 | +2.1 | +3.1 | +2.0 (+2.3), n=3036 | +2.3 (+2.1), n=1856 |
| 5 | 2512 | 46.1 | 43.2 | +2.9 | +2.9 | +0.9 (+0.7), n=1568 | +6.1 (+3.9), n=944 |

### each check alone: pattern ALL
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 37101 | 21.6 | 21.7 | -0.1 | -0.5 | -0.1 (-0.2), n=22184 | -0.2 (-0.5), n=14917 |
| pass | 10456 | 40.4 | 39.7 | +0.7 | +1.5 | +0.4 (+0.6), n=6319 | +1.2 (+1.6), n=4137 |

### each check alone: pattern venue
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 34459 | 21.4 | 21.4 | +0.0 | +0.1 | +0.0 (+0.2), n=20595 | -0.0 (-0.0), n=13864 |
| pass | 13098 | 37.1 | 36.9 | +0.2 | +0.5 | +0.0 (+0.1), n=7908 | +0.5 (+0.7), n=5190 |

### each check alone: shot attempts
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 35867 | 21.6 | 22.4 | -0.7 | -3.4 | -0.8 (-2.7), n=20985 | -0.7 (-2.1), n=14882 |
| pass | 11690 | 38.2 | 35.6 | +2.6 | +5.9 | +2.3 (+4.3), n=7518 | +3.0 (+4.1), n=4172 |

### each check alone: line (ice-time proxy)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 24224 | 17.5 | 19.1 | -1.6 | -6.3 | -2.0 (-6.1), n=13873 | -1.0 (-2.6), n=10351 |
| pass | 23333 | 34.2 | 32.4 | +1.8 | +6.0 | +2.0 (+5.3), n=14630 | +1.4 (+2.9), n=8703 |

### each check alone: ice time holding
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 23877 | 24.5 | 25.6 | -1.1 | -4.1 | -1.2 (-3.3), n=14415 | -1.1 (-2.5), n=9462 |
| pass | 23680 | 26.9 | 25.6 | +1.3 | +4.7 | +1.3 (+3.6), n=14088 | +1.3 (+3.0), n=9592 |

### patterns + attempts (checks 1-3)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| all three | 4856 | 45.1 | 43.2 | +1.8 | +2.6 | +0.7 (+0.7), n=2984 | +3.7 (+3.3), n=1872 |

### FOUR OR MORE
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| 4+ | 7404 | 43.5 | 41.1 | +2.4 | +4.2 | +1.6 (+2.3), n=4604 | +3.6 (+3.9), n=2800 |

### attempts + line + ice time (checks 3-5)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| all three | 5550 | 40.5 | 36.4 | +4.1 | +6.6 | +3.4 (+4.4), n=3585 | +5.5 (+5.1), n=1965 |

### ALL FIVE
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| all five | 2512 | 46.1 | 43.2 | +2.9 | +2.9 | +0.9 (+0.7), n=1568 | +6.1 (+3.9), n=944 |

All five pass: 2512 player-games over 208 game days, about 12.1 a day.

## Goals

### checks passed (of 5)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| 0 | 10993 | 8.6 | 10.0 | -1.4 | -5.0 | -1.4 (-3.8), n=6386 | -1.4 (-3.3), n=4607 |
| 1 | 14490 | 12.5 | 11.8 | +0.6 | +2.4 | +1.0 (+2.8), n=8376 | +0.2 (+0.5), n=6114 |
| 2 | 9397 | 16.8 | 16.5 | +0.3 | +0.8 | +0.8 (+1.7), n=5769 | -0.4 (-0.7), n=3628 |
| 3 | 6021 | 23.0 | 21.9 | +1.1 | +2.1 | +1.2 (+1.9), n=3741 | +0.8 (+1.0), n=2280 |
| 4 | 4408 | 29.4 | 29.2 | +0.2 | +0.2 | -0.2 (-0.2), n=2756 | +0.7 (+0.6), n=1652 |
| 5 | 2248 | 33.1 | 32.8 | +0.3 | +0.3 | -0.3 (-0.2), n=1475 | +1.3 (+0.8), n=773 |

### each check alone: pattern ALL
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 37956 | 13.4 | 13.0 | +0.4 | +2.4 | +0.7 (+3.4), n=22538 | -0.1 (-0.3), n=15418 |
| pass | 9601 | 27.6 | 28.8 | -1.1 | -2.5 | -1.6 (-2.7), n=5965 | -0.4 (-0.6), n=3636 |

### each check alone: pattern venue
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 35642 | 13.1 | 12.7 | +0.5 | +2.7 | +0.7 (+3.1), n=21168 | +0.1 (+0.4), n=14474 |
| pass | 11915 | 25.8 | 26.8 | -1.0 | -2.5 | -1.0 (-2.0), n=7335 | -1.0 (-1.5), n=4580 |

### each check alone: shot attempts
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 35867 | 13.3 | 13.7 | -0.4 | -2.4 | -0.4 (-1.6), n=20985 | -0.5 (-1.8), n=14882 |
| pass | 11690 | 25.5 | 23.9 | +1.7 | +4.4 | +2.0 (+4.2), n=7518 | +1.1 (+1.8), n=4172 |

### each check alone: line (ice-time proxy)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 24224 | 10.4 | 11.2 | -0.7 | -3.7 | -0.8 (-3.2), n=13873 | -0.6 (-1.9), n=10351 |
| pass | 23333 | 22.4 | 21.4 | +0.9 | +3.6 | +1.3 (+3.9), n=14630 | +0.4 (+0.9), n=8703 |

### each check alone: ice time holding
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| fail | 23877 | 15.4 | 16.1 | -0.7 | -3.2 | -0.2 (-0.7), n=14415 | -1.5 (-4.1), n=9462 |
| pass | 23680 | 17.2 | 16.3 | +0.9 | +4.0 | +0.7 (+2.4), n=14088 | +1.2 (+3.3), n=9592 |

### FOUR OR MORE
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| 4+ | 6656 | 30.6 | 30.4 | +0.2 | +0.4 | -0.2 (-0.3), n=4231 | +0.9 (+1.0), n=2425 |

### patterns + attempts (checks 1-3)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| all three | 4323 | 32.6 | 32.7 | -0.1 | -0.2 | -0.3 (-0.3), n=2810 | +0.2 (+0.2), n=1513 |

### ALL FIVE
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| all five | 2248 | 33.1 | 32.8 | +0.3 | +0.3 | -0.3 (-0.2), n=1475 | +1.3 (+0.8), n=773 |

### attempts + line + ice time (checks 3-5)
| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |
|---|---|---|---|---|---|---|---|
| all three | 5550 | 27.2 | 25.0 | +2.2 | +3.9 | +1.9 (+2.8), n=3585 | +2.7 (+2.8), n=1965 |

All five pass: 2248 player-games over 208 game days, about 10.8 a day.

