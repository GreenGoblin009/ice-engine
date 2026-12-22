"""
Ice Engine - Method Backtest
============================
Tests the user's pick method as a whole, on every NHL skater's regular-season
game logs (last season + this season). The method has five checks:

  1. pattern ALL     strong overall hit pattern: last 10 at or over the bar and last 20 backing it
  2. pattern venue   the same pattern in games at tonight's venue (home or away), last 10 there
  3. shot attempts   last-10 shot attempts per game (forwards 4.5+, defensemen 4.0+)
  4. line position   proxy from ice time (lines are not saved for past seasons): forwards 15.5+ min
                     (top-six), defensemen 21+ min (top pair), last 10 games
  5. time on ice     last 5 games' ice time is not below the player's last-20 average (role holding or growing)

Bars (hits in last 10): points 5, assists 4, goals 3. Every game uses ONLY games before it.
For each market: players passing 0-5 checks, each check alone, and all five, as actual hit % against
the plain baseline (last-60-game rate shrunk toward the league rate). Same split by season.

Read-only. Needs SUPABASE_URL and SUPABASE_KEY. Writes reports/method_backtest.md
"""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ice_engine_daily_pull as engine  # noqa: E402
import pattern_backtest as pb  # noqa: E402

K, MIN_PRIOR = pb.K, pb.MIN_PRIOR
BAR = {"points": 5, "assists": 4, "goals": 3}
NAMES = ["pattern ALL", "pattern venue", "shot attempts", "line (ice-time proxy)", "ice time holding"]


def toi_min(t):
    m, s = str(t).split(":")
    return int(m) + int(s) / 60


def run(prev, cur):
    by, pos = pb.load_rows(prev, cur)
    lg = {}
    for col, _ in pb.MARKETS:
        for g in ("F", "D"):
            n = h = 0
            for pid, rs in by.items():
                if (pos.get(pid) == "D") != (g == "D"):
                    continue
                for r in rs:
                    if r[col] is not None:
                        n += 1
                        h += 1 if r[col] > 0.5 else 0
            lg[(col, g)] = h / n if n else 0.3
    stats = defaultdict(lambda: [0, 0.0, 0.0, 0.0])
    days = defaultdict(set)

    def add(col, feat, bucket, season, hit, base):
        for s in (season, "all"):
            a = stats[(col, feat, bucket, s)]
            a[0] += 1
            a[1] += hit
            a[2] += base
            a[3] += base * (1 - base)

    for pid, rs in by.items():
        g = "D" if pos.get(pid) == "D" else "F"
        toi = [toi_min(r["toi"]) for r in rs]
        for col, _ in pb.MARKETS:
            v = [1 if (r[col] or 0) > 0.5 else 0 for r in rs]
            bar = BAR[col]
            for i in range(MIN_PRIOR, len(rs)):
                row = rs[i]
                if row["season"] not in (prev, cur) or row[col] is None:
                    continue
                season = "this season" if row["season"] == cur else "last season"
                hit = v[i]
                win = v[max(0, i - 60):i]
                base = (sum(win) + K * lg[(col, g)]) / (len(win) + K)
                l10, l20 = sum(v[i - 10:i]), sum(v[i - 20:i])
                c1 = l10 >= bar and l20 >= 2 * bar - 1
                same = [v[j] for j in range(i - 1, -1, -1) if rs[j]["home_road"] == row["home_road"]][:10]
                c2 = len(same) >= 6 and sum(same) / len(same) >= bar / 10
                at = [r["shot_attempts"] for r in rs[i - 10:i] if r.get("shot_attempts") is not None]
                c3 = len(at) >= 8 and sum(at) / len(at) >= (4.0 if g == "D" else 4.5)
                t10 = sum(toi[i - 10:i]) / 10
                c4 = t10 >= (21.0 if g == "D" else 15.5)
                c5 = sum(toi[i - 5:i]) / 5 >= sum(toi[i - 20:i]) / 20 - 0.0
                checks = [c1, c2, c3, c4, c5]
                n = sum(checks)
                add(col, "checks passed (of 5)", str(n), season, hit, base)
                for name, c in zip(NAMES, checks):
                    add(col, f"each check alone: {name}", "pass" if c else "fail", season, hit, base)
                if n == 5:
                    add(col, "ALL FIVE", "all five", season, hit, base)
                    days[col].add(row["game_date"])
                if n >= 4:
                    add(col, "FOUR OR MORE", "4+", season, hit, base)
                if c1 and c2 and c3:
                    add(col, "patterns + attempts (checks 1-3)", "all three", season, hit, base)
                if c3 and c4 and c5:
                    add(col, "attempts + line + ice time (checks 3-5)", "all three", season, hit, base)
    return stats, days


def main():
    if not (engine.SUPABASE_URL and engine.SUPABASE_KEY):
        sys.exit("SUPABASE_URL and SUPABASE_KEY must be set.")
    day = engine.nhl_today()
    cur = int(engine.season_for(day))
    prev = cur - 10001
    stats, days = run(prev, cur)
    out = [f"# Ice Engine method backtest ({day})",
           "The user's five-check method on last season + this season. Each game uses only games before it.",
           "Checks: " + "; ".join(f"{i + 1} {n}" for i, n in enumerate(NAMES)) + ".",
           "Baseline = last-60-game rate shrunk toward the league rate. Diff = actual minus baseline, in points; z of 2+ is unlikely luck.",
           "Line position is an ice-time proxy (past lineups are not saved). Power-play time is not used here.", ""]
    for col, label in pb.MARKETS:
        out.append(f"## {label}")
        feats = []
        for k in stats:
            if k[0] == col and k[1] not in feats:
                feats.append(k[1])
        for f in feats:
            out.append(f"\n### {f}")
            out.append("| bucket | n | actual % | baseline % | diff | z | last season diff (z) | this season diff (z) |")
            out.append("|---|---|---|---|---|---|---|---|")
            buckets = []
            for k in stats:
                if k[0] == col and k[1] == f and k[2] not in buckets:
                    buckets.append(k[2])
            for b in sorted(buckets):
                a = pb.fmt(stats[(col, f, b, "all")])
                ls = pb.fmt(stats[(col, f, b, "last season")]) if (col, f, b, "last season") in stats else None
                ts = pb.fmt(stats[(col, f, b, "this season")]) if (col, f, b, "this season") in stats else None
                cell = lambda x: f"{x[3]:+.1f} ({x[4]:+.1f}), n={x[0]}" if x else "-"
                out.append(f"| {b} | {a[0]} | {a[1]:.1f} | {a[2]:.1f} | {a[3]:+.1f} | {a[4]:+.1f} | {cell(ls)} | {cell(ts)} |")
        a = stats.get((col, "ALL FIVE", "all five", "all"))
        if a:
            out.append(f"\nAll five pass: {a[0]} player-games over {len(days[col])} game days, about {a[0] / max(1, len(days[col])):.1f} a day.")
        out.append("")
    os.makedirs("reports", exist_ok=True)
    with open("reports/method_backtest.md", "w") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out[:12]))


if __name__ == "__main__":
    main()
