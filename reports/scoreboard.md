# Projection scoreboard

Updated 2027-01-01 13:23 ET. Uses the last slate report committed before first puck each day.
Brier and log-loss: lower is better. 'Naive' guesses the same average for everyone; the model should beat it.

## Skater chances, 1+ goal / point / assist

| Market | N | Avg predicted | Actual rate | Brier | Naive Brier | Log-loss | Naive log-loss |
|---|---|---|---|---|---|---|---|
| Goal | 12505 | 16.0% | 15.9% | 0.1254 | 0.1335 | 0.4080 | 0.4374 |
| Point | 12505 | 36.5% | 36.6% | 0.2095 | 0.2321 | 0.6078 | 0.6569 |
| Assist | 12505 | 25.3% | 25.6% | 0.1779 | 0.1903 | 0.5377 | 0.5684 |

### Calibration, Goal

| Predicted | N | Avg predicted | Actual |
|---|---|---|---|
| 0-15% | 6126 | 7.7% | 8.3% |
| 15-25% | 3889 | 19.1% | 18.4% |
| 25-35% | 1821 | 28.6% | 27.7% |
| 35-45% | 607 | 39.5% | 37.2% |
| 45-55% | 62 | 46.9% | 48.4% |

### Calibration, Point

| Predicted | N | Avg predicted | Actual |
|---|---|---|---|
| 0-15% | 640 | 11.6% | 15.5% |
| 15-25% | 2735 | 19.9% | 21.6% |
| 25-35% | 2925 | 29.4% | 28.2% |
| 35-45% | 2454 | 39.3% | 39.3% |
| 45-55% | 1706 | 49.1% | 49.4% |
| 55-65% | 1417 | 59.3% | 57.8% |
| 65-75% | 549 | 68.5% | 68.1% |
| 75-100% | 79 | 79.5% | 83.5% |

### Calibration, Assist

| Predicted | N | Avg predicted | Actual |
|---|---|---|---|
| 0-15% | 2358 | 10.9% | 13.8% |
| 15-25% | 4527 | 19.5% | 19.7% |
| 25-35% | 2985 | 29.2% | 28.0% |
| 35-45% | 1595 | 38.8% | 37.9% |
| 45-55% | 731 | 48.7% | 48.4% |
| 55-65% | 272 | 57.6% | 57.7% |
| 65-75% | 37 | 66.9% | 70.3% |

### Point chance by role

| Role | N | Avg predicted | Actual |
|---|---|---|---|
| PP1 | 3748 | 53.4% | 55.7% |
| PP2 | 3589 | 36.8% | 36.1% |
| no PP | 5168 | 23.9% | 23.1% |

## Does recent form add anything? (predicted vs actual by last-3 and last-10 hits)


### Point, by hits in the last 3 games

| Last 3 | N | Avg predicted | Actual |
|---|---|---|---|
| 0/3 | 3478 | 26.6% | 27.4% |
| 1/3 | 4382 | 34.9% | 34.6% |
| 2/3 | 2827 | 44.6% | 43.7% |
| 3/3 | 1013 | 54.5% | 57.2% |

### Goal, by hits in the last 3 games

| Last 3 | N | Avg predicted | Actual |
|---|---|---|---|
| 0/3 | 7133 | 12.6% | 12.4% |
| 1/3 | 3504 | 19.8% | 19.9% |
| 2/3 | 957 | 25.8% | 24.8% |
| 3/3 | 106 | 33.3% | 35.8% |

### Assist, by hits in the last 3 games

| Last 3 | N | Avg predicted | Actual |
|---|---|---|---|
| 0/3 | 5149 | 20.1% | 20.3% |
| 1/3 | 4334 | 26.3% | 27.0% |
| 2/3 | 1860 | 34.3% | 33.9% |
| 3/3 | 357 | 43.0% | 41.5% |

### Point, by hits in the last 10 games

| Last 10 | N | Avg predicted | Actual |
|---|---|---|---|
| 0-2/10 | 4176 | 23.8% | 24.4% |
| 3-4/10 | 4181 | 34.6% | 33.8% |
| 5-6/10 | 2666 | 46.7% | 46.9% |
| 7-8/10 | 1251 | 57.7% | 59.4% |
| 9-10/10 | 231 | 66.0% | 67.1% |

### Point and goal, by the game's projected total

| Projected total | Market | N | Avg predicted | Actual |
|---|---|---|---|---|
| 0-5.9 | Point | 3438 | 35.2% | 35.2% |
| 0-5.9 | Goal | 3438 | 15.5% | 15.6% |
| 5.9-6.2 | Point | 5362 | 36.6% | 37.0% |
| 5.9-6.2 | Goal | 5362 | 16.1% | 15.6% |
| 6.2-6.4 | Point | 2436 | 37.4% | 36.7% |
| 6.2-6.4 | Goal | 2436 | 16.4% | 16.1% |
| 6.4-9 | Point | 1269 | 37.7% | 38.6% |
| 6.4-9 | Goal | 1269 | 16.7% | 17.3% |

## Game totals

Games: 517. Average projected total 6.07, actual 6.33 (actual minus projected: +0.25).
Mean absolute error 1.87 goals, against 1.87 for a flat guess at the average.

| Date | Game | Projected | Actual |
|---|---|---|---|
| 2026-10-15 | BUF@TOR | 6.38 | 9 |
| 2026-10-15 | NYI@OTT | 5.88 | 3 |
| 2026-10-15 | SEA@TBL | 6.06 | 7 |
| 2026-10-15 | VAN@FLA | 6.16 | 5 |
| 2026-10-15 | NYR@NJD | 5.68 | 8 |
| 2026-10-15 | PHI@DET | 5.75 | 3 |
| 2026-10-15 | WPG@CHI | 5.79 | 7 |
| 2026-10-15 | SJS@NSH | 6.11 | 5 |
| 2026-10-15 | STL@MIN | 5.93 | 9 |
| 2026-10-15 | UTA@EDM | 6.53 | 6 |
| 2026-10-15 | CGY@VGK | 6.00 | 8 |
| 2026-10-16 | PIT@COL | 6.59 | 7 |
| 2026-10-16 | BOS@ANA | 6.22 | 6 |
| 2026-10-17 | NJD@WSH | 6.09 | 6 |
| 2026-10-17 | CAR@WPG | 6.08 | 5 |
| 2026-10-17 | VAN@TBL | 6.30 | 6 |
| 2026-10-17 | SEA@FLA | 5.93 | 11 |
| 2026-10-17 | NYI@TOR | 5.93 | 5 |
| 2026-10-17 | BUF@MTL | 6.55 | 7 |
| 2026-10-17 | SJS@DET | 5.94 | 7 |
| 2026-10-17 | OTT@PHI | 5.79 | 4 |
| 2026-10-17 | NYR@CBJ | 5.94 | 1 |
| 2026-10-17 | DAL@CHI | 5.69 | 4 |
| 2026-10-17 | STL@NSH | 5.94 | 7 |
| 2026-10-17 | BOS@LAK | 5.93 | 5 |
| 2026-10-17 | EDM@UTA | 6.50 | 8 |
| 2026-10-17 | PIT@VGK | 6.36 | 8 |
| 2026-10-18 | CBJ@MIN | 6.07 | 3 |
| 2026-10-18 | CAR@CGY | 6.14 | 5 |
| 2026-10-19 | ANA@NYR | 5.93 | 7 |
| 2026-10-19 | COL@PHI | 6.14 | 5 |
| 2026-10-19 | SJS@TOR | 6.32 | 4 |
| 2026-10-19 | PIT@UTA | 6.55 | 9 |
| 2026-10-20 | SJS@MTL | 6.40 | 7 |
| 2026-10-20 | COL@NJD | 6.32 | 7 |
| 2026-10-20 | ANA@NYI | 5.93 | 5 |
| 2026-10-20 | LAK@WSH | 6.04 | 7 |
| 2026-10-20 | TOR@CBJ | 6.14 | 8 |
| 2026-10-20 | WPG@STL | 5.98 | 3 |
| 2026-10-20 | BOS@DAL | 5.72 | 5 |
| 2026-10-20 | MIN@EDM | 6.37 | 7 |
| 2026-10-20 | DET@SEA | 5.98 | 7 |
| 2026-10-20 | CAR@VAN | 6.34 | 9 |
| 2026-10-20 | TBL@VGK | 6.23 | 8 |
| 2026-10-21 | PHI@BUF | 5.95 | 4 |
| 2026-10-21 | FLA@OTT | 6.00 | 6 |
| 2026-10-22 | NSH@BOS | 5.97 | 6 |
| 2026-10-22 | NYR@TOR | 5.87 | 9 |
| 2026-10-22 | SJS@OTT | 6.05 | 8 |
| 2026-10-22 | ANA@NJD | 6.17 | 5 |
| 2026-10-22 | FLA@PIT | 6.43 | 4 |
| 2026-10-22 | LAK@NYI | 5.64 | 5 |
| 2026-10-22 | VGK@STL | 6.19 | 8 |
| 2026-10-22 | WPG@DAL | 5.58 | 5 |
| 2026-10-22 | MIN@CGY | 5.94 | 3 |
| 2026-10-22 | CAR@EDM | 6.58 | 11 |
| 2026-10-22 | UTA@SEA | 6.33 | 8 |
| 2026-10-22 | DET@VAN | 6.06 | 7 |
| 2026-10-23 | MTL@CHI | 6.19 | 5 |
| 2026-10-23 | TBL@COL | 6.43 | 9 |
| 2026-10-24 | ANA@PHI | 5.75 | 9 |
| 2026-10-24 | LAK@NJD | 5.84 | 4 |
| 2026-10-24 | SJS@BOS | 6.13 | 10 |
| 2026-10-24 | NYR@OTT | 5.84 | 11 |
| 2026-10-24 | NSH@PIT | 6.34 | 5 |
| 2026-10-24 | BUF@WSH | 6.37 | 7 |
| 2026-10-24 | VGK@CBJ | 6.20 | 3 |
| 2026-10-24 | CAR@STL | 6.20 | 4 |
| 2026-10-24 | TOR@EDM | 6.67 | 9 |
| 2026-10-24 | TBL@UTA | 6.50 | 9 |
| 2026-10-24 | DET@CGY | 5.73 | 5 |
| 2026-10-24 | MIN@SEA | 6.12 | 6 |
| 2026-10-25 | FLA@CHI | 5.85 | 5 |
| 2026-10-25 | NYI@DAL | 5.36 | 9 |
| 2026-10-25 | MTL@WPG | 6.05 | 3 |
| 2026-10-25 | COL@NSH | 6.26 | 8 |
| 2026-10-25 | MIN@VAN | 6.15 | 6 |
| 2026-10-26 | LAK@NYR | 5.77 | 9 |
| 2026-10-26 | TOR@CGY | 6.03 | 7 |
| 2026-10-26 | DET@EDM | 6.28 | 7 |
| 2026-10-27 | CBJ@PHI | 5.59 | 7 |
| 2026-10-27 | BOS@CAR | 6.14 | 3 |
| 2026-10-27 | LAK@CHI | 5.67 | 3 |
| 2026-10-27 | MTL@STL | 6.20 | 2 |
| 2026-10-27 | NYI@NSH | 5.66 | 7 |
| 2026-10-27 | NJD@DAL | 5.57 | 6 |
| 2026-10-27 | FLA@WPG | 5.71 | 6 |
| 2026-10-27 | MIN@UTA | 6.27 | 4 |
| 2026-10-27 | OTT@VGK | 6.23 | 5 |
| 2026-10-27 | VAN@ANA | 6.39 | 11 |
| 2026-10-27 | BUF@SJS | 6.33 | 2 |
| 2026-10-28 | PHI@WSH | 5.83 | 7 |
| 2026-10-28 | CGY@EDM | 6.31 | 4 |
| 2026-10-28 | NJD@COL | 6.32 | 7 |
| 2026-10-28 | TOR@SEA | 6.39 | 9 |
| 2026-10-29 | WPG@TBL | 6.00 | 10 |
| 2026-10-29 | UTA@PIT | 6.71 | 7 |
| 2026-10-29 | CBJ@CAR | 6.07 | 5 |
| 2026-10-29 | CHI@DET | 5.58 | 5 |
| 2026-10-29 | BOS@STL | 5.90 | 5 |
| 2026-10-29 | WSH@NSH | 6.13 | 7 |
| 2026-10-29 | MTL@DAL | 5.81 | 7 |
| 2026-10-29 | NYI@MIN | 5.76 | 7 |
| 2026-10-29 | BUF@ANA | 6.42 | 13 |
| 2026-10-29 | OTT@LAK | 5.88 | 11 |
| 2026-10-29 | VAN@SJS | 6.35 | 5 |
| 2026-10-30 | NJD@VGK | 5.96 | 7 |
| 2026-10-30 | WPG@FLA | 5.82 | 7 |
| 2026-10-30 | SEA@CGY | 5.93 | 8 |
| 2026-10-31 | CHI@BOS | 5.66 | 9 |
| 2026-10-31 | STL@DET | 5.65 | 9 |
| 2026-10-31 | TBL@NSH | 6.15 | 9 |
| 2026-10-31 | EDM@NYI | 6.15 | 4 |
| 2026-10-31 | BUF@LAK | 6.06 | 5 |
| 2026-10-31 | OTT@SJS | 6.16 | 6 |
| 2026-10-31 | PIT@MTL | 6.38 | 9 |
| 2026-10-31 | TOR@VAN | 6.43 | 6 |
| 2026-10-31 | CBJ@DAL | 5.76 | 4 |
| 2026-10-31 | CGY@COL | 6.15 | 7 |
| 2026-11-01 | WPG@CAR | 6.00 | 7 |
| 2026-11-01 | MIN@WSH | 6.04 | 6 |
| 2026-11-01 | UTA@PHI | 5.95 | 9 |
| 2026-11-01 | EDM@NYR | 6.32 | 5 |
| 2026-11-01 | OTT@ANA | 6.41 | 9 |
| 2026-11-02 | VGK@BOS | 6.12 | 5 |
| 2026-11-02 | DET@FLA | 5.76 | 8 |
| 2026-11-02 | COL@CHI | 6.18 | 7 |
| 2026-11-02 | CGY@SJS | 5.67 | 3 |
| 2026-11-03 | UTA@TOR | 6.53 | 5 |
| 2026-11-03 | WPG@MTL | 5.96 | 9 |
| 2026-11-03 | DET@TBL | 6.13 | 6 |
| 2026-11-03 | STL@NYR | 5.88 | 4 |
| 2026-11-03 | MIN@PHI | 5.60 | 6 |
| 2026-11-03 | VGK@PIT | 6.46 | 5 |
| 2026-11-03 | DAL@WSH | 5.92 | 11 |
| 2026-11-03 | COL@CBJ | 6.25 | 9 |
| 2026-11-03 | EDM@NJD | 6.15 | 7 |
| 2026-11-03 | CAR@NSH | 6.02 | 5 |
| 2026-11-03 | ANA@VAN | 6.51 | 9 |
| 2026-11-04 | OTT@BUF | 6.32 | 3 |
| 2026-11-04 | CHI@FLA | 5.72 | 8 |
| 2026-11-04 | SJS@LAK | 5.72 | 9 |
| 2026-11-04 | CGY@SEA | 5.76 | 3 |
| 2026-11-05 | UTA@MTL | 6.38 | 9 |
| 2026-11-05 | VGK@DET | 5.90 | 3 |
| 2026-11-05 | CHI@TBL | 6.06 | 5 |
| 2026-11-05 | STL@NJD | 5.68 | 9 |
| 2026-11-05 | CAR@NYI | 5.88 | 8 |
| 2026-11-05 | PHI@NYR | 5.60 | 5 |
| 2026-11-05 | BOS@PIT | 6.30 | 8 |
| 2026-11-05 | DAL@CBJ | 5.80 | 3 |
| 2026-11-05 | VAN@WPG | 6.09 | 8 |
| 2026-11-05 | ANA@EDM | 6.76 | 9 |
| 2026-11-05 | NSH@COL | 6.39 | 5 |
| 2026-11-06 | CBJ@BUF | 5.90 | 7 |
| 2026-11-06 | SJS@MIN | 5.87 | 5 |
| 2026-11-06 | ANA@CGY | 5.97 | 8 |
| 2026-11-07 | FLA@WSH | 6.17 | 7 |
| 2026-11-07 | STL@NSH | 5.85 | 4 |
| 2026-11-07 | NYR@SEA | 6.12 | 7 |
| 2026-11-07 | MTL@TOR | 6.31 | 6 |
| 2026-11-07 | UTA@OTT | 6.40 | 6 |
| 2026-11-07 | NJD@NYI | 5.68 | 9 |
| 2026-11-07 | CHI@CAR | 5.98 | 11 |
| 2026-11-07 | SJS@DAL | 5.79 | 7 |
| 2026-11-07 | TBL@MIN | 6.03 | 7 |
| 2026-11-07 | DET@COL | 6.21 | 4 |
| 2026-11-07 | PIT@LAK | 6.16 | 7 |
| 2026-11-07 | VAN@EDM | 6.55 | 6 |
| 2026-11-08 | FLA@BOS | 6.02 | 5 |
| 2026-11-08 | VGK@BUF | 6.10 | 5 |
| 2026-11-08 | TBL@WPG | 6.16 | 7 |
| 2026-11-08 | NJD@TOR | 6.11 | 4 |
| 2026-11-08 | PHI@CGY | 5.23 | 7 |
| 2026-11-08 | PIT@ANA | 6.69 | 7 |
| 2026-11-09 | NYR@EDM | 6.39 | 4 |
| 2026-11-09 | PHI@VAN | 5.77 | 4 |
| 2026-11-09 | NYI@SJS | 5.84 | 5 |
| 2026-11-10 | COL@TOR | 6.50 | 9 |
| 2026-11-10 | MIN@MTL | 5.95 | 3 |
| 2026-11-10 | WSH@OTT | 6.30 | 5 |
| 2026-11-10 | NJD@WPG | 5.87 | 6 |
| 2026-11-10 | FLA@CBJ | 5.83 | 5 |
| 2026-11-10 | DET@STL | 5.75 | 5 |
| 2026-11-10 | NSH@LAK | 5.71 | 3 |
| 2026-11-11 | TBL@BUF | 6.32 | 11 |
| 2026-11-11 | NYR@CGY | 5.60 | 4 |
| 2026-11-11 | PHI@EDM | 6.03 | 5 |
| 2026-11-11 | UTA@VGK | 6.44 | 8 |
| 2026-11-11 | NSH@ANA | 6.22 | 6 |
| 2026-11-11 | PIT@SJS | 6.28 | 5 |
| 2026-11-12 | CAR@SEA | 6.36 | 5 |
| 2026-11-12 | MTL@BOS | 6.08 | 7 |
| 2026-11-12 | MIN@TOR | 6.01 | 7 |
| 2026-11-12 | COL@OTT | 6.44 | 7 |
| 2026-11-12 | WSH@NJD | 6.09 | 7 |
| 2026-11-12 | TBL@CBJ | 6.14 | 4 |
| 2026-11-12 | DET@FLA | 5.86 | 9 |
| 2026-11-12 | BUF@CHI | 6.09 | 5 |
| 2026-11-12 | WPG@DAL | 5.82 | 11 |
| 2026-11-12 | STL@UTA | 6.21 | 1 |
| 2026-11-12 | NYI@LAK | 5.66 | 7 |
| 2026-11-13 | NYR@VAN | 6.04 | 6 |
| 2026-11-13 | NSH@VGK | 5.90 | 5 |
| 2026-11-14 | SEA@CAR | 6.34 | 6 |
| 2026-11-14 | WPG@CHI | 5.86 | 9 |
| 2026-11-14 | MIN@BOS | 5.88 | 8 |
| 2026-11-14 | EDM@TOR | 6.56 | 1 |
| 2026-11-14 | COL@MTL | 6.40 | 5 |
| 2026-11-14 | DET@TBL | 6.21 | 2 |
| 2026-11-14 | OTT@PIT | 6.35 | 5 |
| 2026-11-14 | NJD@WSH | 6.15 | 11 |
| 2026-11-14 | PHI@CBJ | 5.53 | 7 |
| 2026-11-14 | FLA@STL | 5.85 | 5 |
| 2026-11-14 | BUF@DAL | 6.13 | 2 |
| 2026-11-14 | SJS@UTA | 6.31 | 11 |
| 2026-11-14 | NYI@ANA | 6.28 | 8 |
| 2026-11-14 | CGY@LAK | 5.50 | 5 |
| 2026-11-15 | EDM@PHI | 5.86 | 7 |
| 2026-11-15 | FLA@DAL | 5.89 | 3 |
| 2026-11-15 | CGY@ANA | 6.04 | 7 |
| 2026-11-15 | VAN@VGK | 6.24 | 9 |
| 2026-11-15 | NSH@SJS | 5.78 | 6 |
| 2026-11-16 | MTL@NYR | 6.02 | 4 |
| 2026-11-16 | VAN@UTA | 6.44 | 5 |
| 2026-11-17 | LAK@BOS | 6.03 | 3 |
| 2026-11-17 | EDM@FLA | 6.01 | 7 |
| 2026-11-17 | CBJ@NYI | 5.78 | 6 |
| 2026-11-17 | BUF@PHI | 5.85 | 7 |
| 2026-11-17 | OTT@WPG | 6.09 | 3 |
| 2026-11-17 | WSH@TBL | 6.53 | 7 |
| 2026-11-17 | TOR@CHI | 6.10 | 9 |
| 2026-11-17 | ANA@STL | 6.26 | 14 |
| 2026-11-17 | NSH@MIN | 5.67 | 10 |
| 2026-11-17 | DAL@VGK | 5.97 | 7 |
| 2026-11-17 | CGY@SJS | 5.78 | 7 |
| 2026-11-18 | BOS@DET | 5.98 | 5 |
| 2026-11-18 | MTL@NJD | 6.10 | 5 |
| 2026-11-18 | COL@UTA | 6.64 | 5 |
| 2026-11-19 | LAK@TOR | 6.12 | 7 |
| 2026-11-19 | PHI@OTT | 5.78 | 11 |
| 2026-11-19 | STL@PIT | 6.14 | 7 |
| 2026-11-19 | BUF@WSH | 6.37 | 9 |
| 2026-11-19 | MTL@CAR | 6.18 | 3 |
| 2026-11-19 | NYI@WPG | 5.89 | 7 |
| 2026-11-19 | EDM@TBL | 6.25 | 4 |
| 2026-11-19 | CBJ@CHI | 5.72 | 6 |
| 2026-11-19 | MIN@CGY | 5.65 | 5 |
| 2026-11-19 | ANA@COL | 6.76 | 4 |
| 2026-11-19 | VAN@SEA | 6.27 | 6 |
| 2026-11-19 | DAL@VGK | 6.00 | 7 |
| 2026-11-22 | CAR@NYR | 5.95 | 7 |
| 2026-11-22 | BUF@TBL | 6.24 | 8 |
| 2026-11-22 | EDM@STL | 6.29 | 9 |
| 2026-11-22 | PIT@DAL | 6.15 | 1 |
| 2026-11-22 | CHI@VAN | 5.92 | 9 |
| 2026-11-23 | CBJ@NJD | 5.96 | 5 |
| 2026-11-23 | LAK@MTL | 5.89 | 3 |
| 2026-11-23 | CGY@OTT | 5.75 | 3 |
| 2026-11-23 | TOR@NYI | 6.13 | 6 |
| 2026-11-23 | UTA@WPG | 6.11 | 6 |
| 2026-11-23 | ANA@SEA | 6.47 | 5 |
| 2026-11-23 | MIN@SJS | 5.84 | 7 |
| 2026-11-24 | VGK@EDM | 6.35 | 8 |
| 2026-11-25 | WPG@BOS | 6.04 | 6 |
| 2026-11-25 | NYR@BUF | 6.00 | 6 |
| 2026-11-25 | CAR@TBL | 6.22 | 4 |
| 2026-11-25 | OTT@FLA | 6.01 | 8 |
| 2026-11-25 | STL@NYI | 5.94 | 5 |
| 2026-11-25 | CGY@PIT | 5.98 | 9 |
| 2026-11-25 | PHI@WSH | 6.19 | 10 |
| 2026-11-25 | NJD@CBJ | 5.95 | 5 |
| 2026-11-25 | VAN@DET | 5.94 | 6 |
| 2026-11-25 | NSH@DAL | 5.63 | 4 |
| 2026-11-25 | UTA@MIN | 6.07 | 7 |
| 2026-11-25 | MTL@COL | 6.28 | 6 |
| 2026-11-25 | CHI@SEA | 6.04 | 4 |
| 2026-11-25 | SJS@ANA | 6.38 | 7 |
| 2026-11-27 | TOR@BOS | 6.47 | 4 |
| 2026-11-27 | CGY@NJD | 5.89 | 8 |
| 2026-11-27 | UTA@NSH | 5.99 | 11 |
| 2026-11-27 | DAL@STL | 5.80 | 8 |
| 2026-11-27 | OTT@TBL | 6.13 | 8 |
| 2026-11-27 | VAN@PHI | 5.94 | 7 |
| 2026-11-27 | FLA@WSH | 6.44 | 5 |
| 2026-11-27 | DET@CBJ | 5.68 | 2 |
| 2026-11-27 | COL@MIN | 6.15 | 7 |
| 2026-11-27 | LAK@ANA | 6.12 | 8 |
| 2026-11-27 | VGK@SJS | 6.07 | 5 |
| 2026-11-27 | NYR@CHI | 5.70 | 3 |
| 2026-11-27 | WPG@NYI | 5.67 | 4 |
| 2026-11-27 | PIT@BUF | 6.39 | 9 |
| 2026-11-27 | SEA@EDM | 6.39 | 6 |
| 2026-11-28 | MTL@VGK | 6.19 | 8 |
| 2026-11-28 | TBL@FLA | 6.24 | 3 |
| 2026-11-28 | NSH@DET | 5.69 | 5 |
| 2026-11-28 | WPG@NJD | 5.96 | 3 |
| 2026-11-28 | CGY@NYR | 5.58 | 1 |
| 2026-11-28 | TOR@PIT | 6.52 | 5 |
| 2026-11-28 | OTT@CAR | 6.07 | 5 |
| 2026-11-28 | WSH@STL | 6.39 | 5 |
| 2026-11-28 | NYI@PHI | 5.64 | 3 |
| 2026-11-28 | UTA@DAL | 6.05 | 11 |
| 2026-11-28 | SJS@COL | 6.27 | 9 |
| 2026-11-28 | ANA@LAK | 6.16 | 9 |
| 2026-11-28 | EDM@SEA | 6.40 | 5 |
| 2026-11-30 | OTT@NSH | 5.92 | 5 |
| 2026-11-30 | CAR@NYR | 5.88 | 5 |
| 2026-11-30 | CBJ@PIT | 6.06 | 8 |
| 2026-11-30 | PHI@TOR | 6.05 | 5 |
| 2026-11-30 | CHI@WPG | 5.60 | 5 |
| 2026-11-30 | MTL@UTA | 6.45 | 1 |
| 2026-12-01 | CGY@DET | 5.56 | 4 |
| 2026-12-01 | FLA@NYI | 5.73 | 9 |
| 2026-12-01 | VAN@WSH | 6.48 | 3 |
| 2026-12-01 | SJS@NJD | 6.12 | 7 |
| 2026-12-01 | COL@BOS | 6.37 | 9 |
| 2026-12-01 | BUF@EDM | 6.59 | 5 |
| 2026-12-01 | DAL@SEA | 5.93 | 6 |
| 2026-12-01 | MIN@ANA | 6.42 | 9 |
| 2026-12-01 | VGK@LAK | 6.02 | 7 |
| 2026-12-02 | TBL@MTL | 6.36 | 3 |
| 2026-12-02 | PIT@STL | 6.28 | 5 |
| 2026-12-02 | WPG@UTA | 6.02 | 11 |
| 2026-12-03 | FLA@TOR | 6.12 | 3 |
| 2026-12-03 | NJD@OTT | 6.14 | 6 |
| 2026-12-03 | COL@DET | 5.96 | 4 |
| 2026-12-03 | SJS@NYR | 5.85 | 13 |
| 2026-12-03 | CBJ@CAR | 5.93 | 5 |
| 2026-12-03 | NYI@PHI | 5.66 | 5 |
| 2026-12-03 | CHI@NSH | 5.61 | 6 |
| 2026-12-03 | BUF@CGY | 5.86 | 4 |
| 2026-12-03 | WSH@EDM | 6.68 | 6 |
| 2026-12-03 | DAL@SEA | 5.96 | 7 |
| 2026-12-03 | UTA@VGK | 6.38 | 7 |
| 2026-12-03 | MIN@LAK | 5.89 | 8 |
| 2026-12-04 | SJS@NYI | 5.96 | 5 |
| 2026-12-04 | CHI@STL | 5.73 | 3 |
| 2026-12-04 | BUF@VAN | 6.12 | 10 |
| 2026-12-04 | SEA@ANA | 6.51 | 11 |
| 2026-12-05 | DET@BOS | 5.99 | 9 |
| 2026-12-05 | FLA@MTL | 6.14 | 6 |
| 2026-12-05 | CBJ@NSH | 5.73 | 3 |
| 2026-12-05 | NJD@PIT | 6.30 | 11 |
| 2026-12-05 | WSH@CGY | 6.05 | 13 |
| 2026-12-05 | TBL@OTT | 6.18 | 4 |
| 2026-12-05 | COL@NYR | 6.02 | 7 |
| 2026-12-05 | TOR@CAR | 6.16 | 7 |
| 2026-12-05 | WPG@VGK | 6.08 | 5 |
| 2026-12-05 | PHI@MIN | 5.92 | 3 |
| 2026-12-05 | UTA@LAK | 6.11 | 5 |
| 2026-12-05 | DAL@VAN | 5.92 | 7 |
| 2026-12-06 | SJS@PIT | 6.38 | 5 |
| 2026-12-06 | NSH@STL | 5.90 | 9 |
| 2026-12-06 | OTT@MTL | 6.12 | 3 |
| 2026-12-06 | EDM@CHI | 6.01 | 6 |
| 2026-12-06 | WPG@ANA | 6.34 | 7 |
| 2026-12-06 | BUF@SEA | 6.12 | 8 |
| 2026-12-07 | COL@NYI | 6.06 | 3 |
| 2026-12-07 | CBJ@TBL | 5.97 | 5 |
| 2026-12-07 | NJD@NYR | 5.98 | 11 |
| 2026-12-07 | WSH@VAN | 6.46 | 6 |
| 2026-12-08 | VGK@MTL | 6.18 | 8 |
| 2026-12-08 | ANA@OTT | 6.46 | 7 |
| 2026-12-08 | BOS@FLA | 6.27 | 10 |
| 2026-12-08 | NYR@CAR | 6.12 | 6 |
| 2026-12-08 | PHI@WPG | 5.76 | 7 |
| 2026-12-08 | CHI@PIT | 5.96 | 8 |
| 2026-12-08 | COL@STL | 6.10 | 7 |
| 2026-12-08 | NSH@CGY | 5.76 | 11 |
| 2026-12-08 | EDM@MIN | 6.38 | 6 |
| 2026-12-08 | SEA@SJS | 6.15 | 9 |
| 2026-12-09 | DET@NJD | 5.92 | 8 |
| 2026-12-09 | TOR@DAL | 5.92 | 3 |
| 2026-12-09 | SJS@LAK | 5.89 | 9 |
| 2026-12-10 | EDM@BUF | 6.38 | 4 |
| 2026-12-10 | ANA@MTL | 6.56 | 7 |
| 2026-12-10 | VGK@OTT | 5.98 | 7 |
| 2026-12-10 | BOS@TBL | 6.55 | 6 |
| 2026-12-10 | PIT@FLA | 6.19 | 2 |
| 2026-12-10 | CGY@NYI | 5.75 | 5 |
| 2026-12-10 | MIN@CBJ | 5.76 | 11 |
| 2026-12-10 | CHI@WPG | 5.69 | 7 |
| 2026-12-10 | STL@UTA | 6.18 | 4 |
| 2026-12-10 | NSH@VAN | 6.13 | 6 |
| 2026-12-10 | WSH@SEA | 6.36 | 9 |
| 2026-12-11 | NYR@DET | 5.85 | 9 |
| 2026-12-11 | CGY@PHI | 5.60 | 4 |
| 2026-12-11 | NYI@CAR | 5.95 | 5 |
| 2026-12-11 | LAK@SJS | 5.93 | 7 |
| 2026-12-12 | NJD@BOS | 6.36 | 8 |
| 2026-12-12 | MTL@CBJ | 5.78 | 7 |
| 2026-12-12 | PIT@TBL | 6.38 | 3 |
| 2026-12-12 | WPG@MIN | 6.11 | 4 |
| 2026-12-12 | ANA@BUF | 6.44 | 5 |
| 2026-12-12 | VGK@TOR | 6.13 | 7 |
| 2026-12-12 | EDM@OTT | 6.17 | 1 |
| 2026-12-12 | FLA@DET | 5.82 | 9 |
| 2026-12-12 | UTA@CHI | 6.01 | 8 |
| 2026-12-12 | STL@DAL | 5.80 | 12 |
| 2026-12-12 | WSH@COL | 6.43 | 2 |
| 2026-12-12 | VAN@LAK | 5.99 | 5 |
| 2026-12-12 | NSH@SEA | 6.05 | 5 |
| 2026-12-13 | BOS@CAR | 6.36 | 5 |
| 2026-12-13 | CBJ@NYR | 5.81 | 3 |
| 2026-12-13 | ANA@TOR | 6.40 | 7 |
| 2026-12-13 | TBL@STL | 6.33 | 9 |
| 2026-12-14 | BUF@OTT | 5.95 | 7 |
| 2026-12-14 | FLA@PHI | 5.70 | 7 |
| 2026-12-14 | EDM@MTL | 6.24 | 5 |
| 2026-12-14 | UTA@COL | 6.36 | 5 |
| 2026-12-14 | VAN@SJS | 6.21 | 7 |
| 2026-12-15 | FLA@BOS | 6.21 | 7 |
| 2026-12-15 | CGY@BUF | 5.88 | 7 |
| 2026-12-15 | NYR@NJD | 6.11 | 5 |
| 2026-12-15 | TBL@PIT | 6.35 | 8 |
| 2026-12-15 | CAR@CBJ | 5.78 | 10 |
| 2026-12-15 | LAK@DET | 5.74 | 3 |
| 2026-12-15 | WPG@STL | 6.07 | 3 |
| 2026-12-15 | SEA@NSH | 6.07 | 10 |
| 2026-12-15 | TOR@MIN | 6.20 | 5 |
| 2026-12-15 | NYI@UTA | 6.07 | 5 |
| 2026-12-15 | WSH@DAL | 6.01 | 4 |
| 2026-12-16 | NYR@PHI | 5.75 | 6 |
| 2026-12-16 | NYI@COL | 6.03 | 8 |
| 2026-12-16 | VAN@ANA | 6.53 | 6 |
| 2026-12-16 | SJS@VGK | 6.18 | 7 |
| 2026-12-17 | STL@BOS | 6.40 | 8 |
| 2026-12-17 | CGY@TBL | 6.12 | 7 |
| 2026-12-17 | LAK@PIT | 5.89 | 5 |
| 2026-12-17 | DET@WSH | 5.87 | 5 |
| 2026-12-17 | SEA@CBJ | 5.93 | 7 |
| 2026-12-17 | TOR@NJD | 6.08 | 3 |
| 2026-12-17 | DAL@EDM | 6.04 | 6 |
| 2026-12-17 | CAR@UTA | 6.23 | 1 |
| 2026-12-18 | CHI@OTT | 5.85 | 6 |
| 2026-12-18 | NSH@NYR | 6.01 | 6 |
| 2026-12-18 | DET@PHI | 5.63 | 7 |
| 2026-12-18 | SEA@PIT | 6.26 | 9 |
| 2026-12-18 | MTL@BUF | 6.14 | 7 |
| 2026-12-18 | ANA@MIN | 6.65 | 5 |
| 2026-12-18 | CAR@COL | 6.22 | 7 |
| 2026-12-18 | NYI@VGK | 6.00 | 5 |
| 2026-12-19 | BOS@NJD | 6.33 | 7 |
| 2026-12-19 | CGY@FLA | 5.90 | 5 |
| 2026-12-19 | UTA@EDM | 6.22 | 5 |
| 2026-12-19 | TBL@TOR | 6.23 | 6 |
| 2026-12-19 | STL@WSH | 6.21 | 7 |
| 2026-12-19 | LAK@CBJ | 5.66 | 11 |
| 2026-12-19 | MTL@MIN | 6.15 | 7 |
| 2026-12-19 | DAL@WPG | 5.86 | 6 |
| 2026-12-19 | SJS@VAN | 6.14 | 3 |
| 2026-12-21 | WSH@TOR | 6.18 | 3 |
| 2026-12-21 | STL@FLA | 6.04 | 12 |
| 2026-12-21 | CBJ@PHI | 5.57 | 7 |
| 2026-12-21 | UTA@VAN | 6.13 | 6 |
| 2026-12-21 | CAR@VGK | 6.16 | 5 |
| 2026-12-22 | STL@TBL | 6.27 | 3 |
| 2026-12-22 | BOS@NYI | 6.17 | 7 |
| 2026-12-22 | NJD@NYR | 6.02 | 5 |
| 2026-12-22 | BUF@PIT | 6.17 | 7 |
| 2026-12-22 | MTL@CBJ | 5.80 | 7 |
| 2026-12-22 | TOR@DET | 5.94 | 9 |
| 2026-12-22 | WPG@NSH | 5.96 | 5 |
| 2026-12-22 | CGY@DAL | 5.81 | 7 |
| 2026-12-22 | LAK@MIN | 6.13 | 12 |
| 2026-12-22 | VGK@ANA | 6.42 | 4 |
| 2026-12-22 | SJS@SEA | 6.21 | 7 |
| 2026-12-26 | TBL@FLA | 6.15 | 5 |
| 2026-12-26 | NYI@BOS | 6.10 | 7 |
| 2026-12-26 | NJD@BUF | 6.12 | 6 |
| 2026-12-26 | TOR@MTL | 6.09 | 5 |
| 2026-12-26 | PIT@CAR | 6.21 | 10 |
| 2026-12-26 | DET@NSH | 5.82 | 4 |
| 2026-12-26 | WPG@MIN | 6.19 | 5 |
| 2026-12-26 | CBJ@WSH | 5.98 | 10 |
| 2026-12-26 | VAN@CGY | 5.87 | 3 |
| 2026-12-26 | UTA@LAK | 6.09 | 4 |
| 2026-12-26 | VGK@SJS | 6.05 | 7 |
| 2026-12-27 | PHI@CHI | 5.67 | 4 |
| 2026-12-27 | NYR@STL | 6.15 | 6 |
| 2026-12-27 | EDM@CBJ | 5.98 | 7 |
| 2026-12-27 | DAL@MTL | 5.84 | 5 |
| 2026-12-27 | BOS@NJD | 6.46 | 5 |
| 2026-12-27 | OTT@NYI | 5.81 | 3 |
| 2026-12-27 | COL@ANA | 6.64 | 7 |
| 2026-12-28 | VGK@MIN | 6.33 | 7 |
| 2026-12-28 | DET@BUF | 5.93 | 8 |
| 2026-12-28 | NSH@FLA | 6.02 | 5 |
| 2026-12-28 | EDM@WSH | 6.15 | 6 |
| 2026-12-28 | TBL@CAR | 6.26 | 8 |
| 2026-12-28 | SJS@WPG | 5.82 | 5 |
| 2026-12-28 | LAK@VAN | 5.86 | 5 |
| 2026-12-29 | CBJ@MTL | 5.92 | 7 |
| 2026-12-29 | DAL@OTT | 5.89 | 7 |
| 2026-12-29 | NSH@TBL | 6.13 | 9 |
| 2026-12-29 | DET@NYR | 5.80 | 9 |
| 2026-12-29 | CAR@PIT | 6.31 | 11 |
| 2026-12-29 | VGK@CHI | 6.10 | 7 |
| 2026-12-29 | SJS@CGY | 5.75 | 6 |
| 2026-12-29 | STL@COL | 6.52 | 8 |
| 2026-12-29 | NJD@UTA | 6.32 | 7 |
| 2026-12-29 | PHI@SEA | 5.93 | 4 |
| 2026-12-29 | TOR@ANA | 6.51 | 7 |
| 2026-12-30 | WSH@NYI | 5.90 | 6 |
| 2026-12-30 | BUF@FLA | 6.16 | 7 |
| 2026-12-30 | EDM@BOS | 6.29 | 5 |
| 2026-12-30 | SEA@VAN | 6.08 | 4 |
| 2026-12-30 | TOR@LAK | 6.00 | 5 |
| 2026-12-31 | PIT@OTT | 6.07 | 9 |
| 2026-12-31 | CAR@DET | 5.91 | 8 |
| 2026-12-31 | MTL@TBL | 6.05 | 5 |
| 2026-12-31 | WSH@CBJ | 6.14 | 11 |
| 2026-12-31 | STL@VGK | 6.34 | 6 |
| 2026-12-31 | COL@UTA | 6.44 | 3 |
| 2026-12-31 | WPG@CGY | 5.77 | 7 |
| 2026-12-31 | NYR@DAL | 5.92 | 9 |

## Data notes

- 2026-10-15: 359 skaters in the report, 9 not matched to a final box score
- 2026-10-16: 61 skaters in the report, 1 not matched to a final box score
- 2026-10-17: 226 skaters in the report, 4 not matched to a final box score
- 2026-10-18: 60 skaters in the report, 1 not matched to a final box score
- 2026-10-19: 119 skaters in the report, 5 not matched to a final box score
- 2026-10-20: 342 skaters in the report, 5 not matched to a final box score
- 2026-10-21: 60 skaters in the report, 1 not matched to a final box score
- 2026-10-22: 374 skaters in the report, 9 not matched to a final box score
- 2026-10-23: 63 skaters in the report, 1 not matched to a final box score
- 2026-10-24: 206 skaters in the report, 6 not matched to a final box score
- 2026-10-25: 158 skaters in the report, 2 not matched to a final box score
- 2026-10-26: 88 skaters in the report, 0 not matched to a final box score
- 2026-10-27: 343 skaters in the report, 4 not matched to a final box score
- 2026-10-28: 124 skaters in the report, 0 not matched to a final box score
- 2026-10-29: 313 skaters in the report, 3 not matched to a final box score
- 2026-10-30: 98 skaters in the report, 2 not matched to a final box score
- 2026-10-31: 186 skaters in the report, 11 not matched to a final box score
- 2026-11-01: 158 skaters in the report, 5 not matched to a final box score
- 2026-11-02: 128 skaters in the report, 0 not matched to a final box score
- 2026-11-03: 297 skaters in the report, 4 not matched to a final box score
- 2026-11-04: 129 skaters in the report, 1 not matched to a final box score
- 2026-11-05: 333 skaters in the report, 4 not matched to a final box score
- 2026-11-06: 99 skaters in the report, 4 not matched to a final box score
- 2026-11-07: 102 skaters in the report, 1 not matched to a final box score
- 2026-11-08: 98 skaters in the report, 4 not matched to a final box score
- 2026-11-09: 99 skaters in the report, 2 not matched to a final box score
- 2026-11-10: 235 skaters in the report, 1 not matched to a final box score
- 2026-11-11: 204 skaters in the report, 3 not matched to a final box score
- 2026-11-12: 32 skaters in the report, 0 not matched to a final box score
- 2026-11-13: 67 skaters in the report, 1 not matched to a final box score
- 2026-11-14: 64 skaters in the report, 1 not matched to a final box score
- 2026-11-15: 169 skaters in the report, 4 not matched to a final box score
- 2026-11-16: 62 skaters in the report, 1 not matched to a final box score
- 2026-11-17: 363 skaters in the report, 5 not matched to a final box score
- 2026-11-18: 100 skaters in the report, 0 not matched to a final box score
- 2026-11-19: 296 skaters in the report, 3 not matched to a final box score
- 2026-11-21: report has no skater section; skipped
- 2026-11-22: 100 skaters in the report, 6 not matched to a final box score
- 2026-11-23: 225 skaters in the report, 2 not matched to a final box score
- 2026-11-24: 36 skaters in the report, 0 not matched to a final box score
- 2026-11-25: 426 skaters in the report, 6 not matched to a final box score
- 2026-11-27: 332 skaters in the report, 6 not matched to a final box score
- 2026-11-28: 196 skaters in the report, 9 not matched to a final box score
- 2026-11-29: report has no skater section; skipped
- 2026-11-30: 35 skaters in the report, 1 not matched to a final box score
- 2026-12-01: 301 skaters in the report, 10 not matched to a final box score
- 2026-12-02: 96 skaters in the report, 3 not matched to a final box score
- 2026-12-03: 403 skaters in the report, 6 not matched to a final box score
- 2026-12-04: 127 skaters in the report, 6 not matched to a final box score
- 2026-12-05: 166 skaters in the report, 3 not matched to a final box score
- 2026-12-06: 66 skaters in the report, 3 not matched to a final box score
- 2026-12-07: 30 skaters in the report, 1 not matched to a final box score
- 2026-12-08: 335 skaters in the report, 7 not matched to a final box score
- 2026-12-09: 97 skaters in the report, 4 not matched to a final box score
- 2026-12-10: 361 skaters in the report, 4 not matched to a final box score
- 2026-12-11: 132 skaters in the report, 6 not matched to a final box score
- 2026-12-12: 127 skaters in the report, 4 not matched to a final box score
- 2026-12-13: 61 skaters in the report, 0 not matched to a final box score
- 2026-12-14: 106 skaters in the report, 1 not matched to a final box score
- 2026-12-15: 370 skaters in the report, 2 not matched to a final box score
- 2026-12-16: 129 skaters in the report, 4 not matched to a final box score
- 2026-12-17: 272 skaters in the report, 0 not matched to a final box score
- 2026-12-18: 69 skaters in the report, 3 not matched to a final box score
- 2026-12-19: 94 skaters in the report, 2 not matched to a final box score
- 2026-12-21: 33 skaters in the report, 1 not matched to a final box score
- 2026-12-22: 372 skaters in the report, 6 not matched to a final box score
- 2026-12-26: 378 skaters in the report, 4 not matched to a final box score
- 2026-12-27: 237 skaters in the report, 3 not matched to a final box score
- 2026-12-28: 70 skaters in the report, 1 not matched to a final box score
- 2026-12-29: 377 skaters in the report, 6 not matched to a final box score
- 2026-12-30: 165 skaters in the report, 3 not matched to a final box score
- 2026-12-31: 205 skaters in the report, 8 not matched to a final box score
- 2027-01-01: 169 skaters in the report, 169 not matched to a final box score
