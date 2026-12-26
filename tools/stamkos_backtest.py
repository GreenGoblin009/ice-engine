"""
Ice Engine - Stamkos rules backtest (read-only). Last season + this season, each game uses only earlier games.
For goals / assists / points: actual hit % of the picks against the plain baseline (last-60-game rate shrunk
toward the league rate), by variant of the rule. Writes reports/stamkos_backtest.md
"""
import os, sys
from collections import defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ice_engine_daily_pull as engine  # noqa
import pattern_backtest as pb  # noqa
import stamkos_rules as R  # noqa

K, MIN_PRIOR = pb.K, pb.MIN_PRIOR


def run(prev, cur):
    by, pos = pb.load_rows(prev, cur)
    lg = {}
    for col, _ in pb.MARKETS:
        for g in ("F", "D"):
            n = h = 0
            for pid, rs in by.items():
                if (pos.get(pid) == "D") != (g == "D"): continue
                for r in rs:
                    if r[col] is not None:
                        n += 1; h += 1 if r[col] > 0.5 else 0
            lg[(col, g)] = h / n if n else 0.3
    stats = defaultdict(lambda: [0, 0.0, 0.0, 0.0])
    days = defaultdict(set)

    def add(col, name, season, hit, base):
        for s in (season, "all"):
            a = stats[(col, name, s)]
            a[0] += 1; a[1] += hit; a[2] += base; a[3] += base * (1 - base)

    for pid, rs in by.items():
        g = "D" if pos.get(pid) == "D" else "F"
        for col, _ in pb.MARKETS:
            v = [1 if (r[col] or 0) > 0.5 else 0 for r in rs]
            for i in range(max(MIN_PRIOR, 30), len(rs)):
                row = rs[i]
                if row["season"] not in (prev, cur) or row[col] is None: continue
                season = "this season" if row["season"] == cur else "last season"
                win = v[max(0, i - 60):i]
                base = (sum(win) + K * lg[(col, g)]) / (len(win) + K)
                prior = rs[max(0, i - 120):i][::-1]
                ev = R.evaluate(prior, col, row["home_road"], row["season"])
                if not ev["views"]["L50 all"]: continue
                hit = v[i]
                b = R.base_ok(ev)
                if b:
                    add(col, "A. perfect look (venue + all but one view)", season, hit, base)
                    if ev["cur"] >= 1: add(col, "B. A + missed last game", season, hit, base)
                    if R.rest_ok(ev, col): add(col, "C. A + last-game rule for this stat", season, hit, base)
                    if R.rest_ok(ev, col) and ev["shots_ok"]:
                        add(col, "D. C + shot attempts decent (L4 vs L10)", season, hit, base)
                        days[col].add(row["game_date"])
                    if R.rest_ok(ev, col) and ev["atcap"]:
                        add(col, "F. C + at his cap (misses now >= cap-1, 'due')", season, hit, base)
                        if ev["shots_ok"]: add(col, "G. F + shot attempts decent", season, hit, base)
                    if ev["okc"] == ev["avail"] and ev["avail"] >= 3 and R.rest_ok(ev, col):
                        add(col, "E. C + perfect in every view", season, hit, base)
                if not b:
                    add(col, "Not a match (control)", season, hit, base)
    return stats, days


def main():
    day = engine.nhl_today(); cur = int(engine.season_for(day)); prev = cur - 10001
    stats, days = run(prev, cur)
    out = [f"# Stamkos rules backtest ({day})", "Last season + this season; each game uses only games before it. No prices in history, so this is hit rate vs baseline.",
           "Baseline = last-60-game rate shrunk toward the league rate. diff = actual minus baseline (points); z of 2+ is unlikely luck.", ""]
    for col, label in pb.MARKETS:
        out += [f"## {label}", "| rule | n | actual % | baseline % | diff | z | last season | this season |", "|---|---|---|---|---|---|---|---|"]
        names = sorted({k[1] for k in stats if k[0] == col})
        for nm in names:
            a = pb.fmt(stats[(col, nm, "all")])
            cell = lambda s: (lambda x: f"{x[3]:+.1f} (z{x[4]:+.1f}) n={x[0]}")(pb.fmt(stats[(col, nm, s)])) if (col, nm, s) in stats else "-"
            out.append(f"| {nm} | {a[0]} | {a[1]:.1f} | {a[2]:.1f} | {a[3]:+.1f} | {a[4]:+.1f} | {cell('last season')} | {cell('this season')} |")
        d = stats.get((col, "D. C + shot attempts decent (L4 vs L10)", "all"))
        if d: out.append(f"\nRule D: {d[0]} player-games over {len(days[col])} days, about {d[0] / max(1, len(days[col])):.1f} a day.")
        out.append("")
    os.makedirs("reports", exist_ok=True)
    open("reports/stamkos_backtest.md", "w").write("\n".join(out) + "\n")
    print("\n".join(out[:30]))


if __name__ == "__main__":
    main()
