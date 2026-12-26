"""
Ice Engine - Pattern read (report only). Reads every skater on today's slate the way the user does:
goals / assists / points, each over ALL, HOME, AWAY (last 50 games, venue filter applied after, like the site).
Writes reports/pattern_read.md and reports/pattern_read.json
"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ice_engine_daily_pull as engine  # noqa
import slate_report as sr  # noqa

COLS = "player_id,game_id,game_date,home_road,goals,assists,points,sog,shot_attempts,toi"
STATS = {"goals": ("Goals", "player_goal_scorer_anytime", 7), "assists": ("Assists", "player_assists", 6), "points": ("Points", "player_points", 4)}


def scope(vals):
    """vals: 0/1 list, most recent first."""
    n = len(vals)
    hit = [i for i, v in enumerate(vals) if v]
    if n < 8 or len(hit) < 2:
        return None
    gaps = [hit[i + 1] - hit[i] - 1 for i in range(len(hit) - 1)]
    longest = max(gaps + [hit[0], n - 1 - hit[-1]])
    hs = set(hit)
    cand = [i for i in hit if i >= 1]
    run = 0
    i = hit[0]
    while i in hs:
        run += 1; i += 1
    return dict(n=n, hits=len(hit), rate=len(hit) / n, cur=hit[0], avg=n / len(hit), longest=longest,
                b2b=sum(1 for i in cand if (i - 1) in hs) / max(1, len(cand)), lastrun=run,
                broke=(hit[0] >= 3 and run >= 3) if hit[0] else False)


def avg(a):
    return sum(a) / len(a) if a else 0.0


def main():
    day = engine.nhl_today(); day_s = day.isoformat(); cur_season = int(engine.season_for(day))
    games = sr.select(f"games?season=eq.{cur_season}&game_date=eq.{day_s}&game_type=eq.2&select=id,away,home&order=id.asc")
    players = {p["id"]: p for p in sr.select("players?select=id,name,team,pos&order=id.asc")}
    lineups = sr.select(f"daily_lineups?lineup_date=eq.{day_s}&select=*&order=team.asc,list_order.asc")
    odds = sr.select(f"player_odds?game_date=eq.{day_s}&side=eq.Over&select=player_id,market,line,book,price&order=player_name.asc,market.asc,book.asc")
    best = {}
    for o in odds:
        if o["player_id"] and float(o["line"]) == 0.5:
            k = (o["player_id"], o["market"])
            if k not in best or o["price"] > best[k]["price"]:
                best[k] = o
    gm = {}
    for g in games:
        gm[g["away"]] = (g, False); gm[g["home"]] = (g, True)
    sk, seen = [], set()
    for l in lineups:
        if l["team"] in gm and l["status"] == "projected" and l["slot"] in ("line", "pair") and l["player_id"] and l["player_id"] not in seen:
            seen.add(l["player_id"]); sk.append(l)
    ids = [s["player_id"] for s in sk]
    fetch = lambda c: sr.select(f"player_game_logs?player_id=in.({','.join(map(str, c))})&game_type=eq.2&select={COLS}&order=game_date.desc,game_id.desc,player_id.asc")
    logs = {i: [] for i in ids}
    with ThreadPoolExecutor(4) as ex:
        for rows in ex.map(fetch, [ids[i:i + 12] for i in range(0, len(ids), 12)]):
            sg = set()
            for r in rows:
                k = (r["player_id"], r["game_id"])
                if k not in sg:
                    sg.add(k); logs[r["player_id"]].append(r)
    out, allp = {}, []
    for l in sk:
        pid = l["player_id"]
        lg = [x for x in logs[pid] if x["goals"] is not None][:50]
        if len(lg) < 30:
            continue
        g, home = gm[l["team"]]
        opp = g["home"] if not home else g["away"]
        tonight = "H" if home else "R"
        att = [x["shot_attempts"] for x in lg if x["shot_attempts"] is not None]
        sog = [x["sog"] for x in lg if x["sog"] is not None]
        a2, a4, a10 = avg(att[:2]), avg(att[:4]), avg(att[:10])
        s4, s10 = avg(sog[:4]), avg(sog[:10])
        shots = dict(att2=a2, att4=a4, att10=a10, sog4=s4, sog10=s10, ok=(a4 >= 0.9 * a10 and a4 >= 2.5) or a2 >= a10)
        rec = dict(name=l["player_name"], team=l["team"], opp=opp, ha="H" if home else "A", line=l["slot_number"], pp=l["pp_unit"], shots=shots, stats={})
        for key, (label, mkt, lim) in STATS.items():
            v = [1 if (x[key] or 0) > 0 else 0 for x in lg]
            allv = scope(v)
            hv = scope([1 if (x[key] or 0) > 0 else 0 for x in lg if x["home_road"] == "H"])
            av = scope([1 if (x[key] or 0) > 0 else 0 for x in lg if x["home_road"] == "R"])
            ven = hv if home else av
            if not allv:
                continue
            flags, pos = [], []
            if allv["longest"] > lim: flags.append(f"long drought {allv['longest']} games")
            if ven and ven["longest"] > lim: flags.append(f"{'home' if home else 'away'} drought {ven['longest']}")
            if ven and ven["n"] >= 12 and ven["rate"] < 0.75 * allv["rate"]: flags.append(f"weak {'home' if home else 'away'} split {ven['hits']}/{ven['n']}")
            if allv["broke"]: flags.append(f"broke a {allv['lastrun']}-game streak, {allv['cur']} misses since")
            if key == "goals" and allv["cur"] == 0: flags.append("scored last game")
            if key != "goals" and allv["cur"] == 0 and allv["b2b"] < 0.45: flags.append(f"hit last game, repeats only {allv['b2b']*100:.0f}%")
            if allv["longest"] <= lim: pos.append("steady")
            if ven and ven["longest"] <= lim and ven["rate"] >= 0.9 * allv["rate"]: pos.append("venue fits")
            if allv["cur"] >= 1 and (allv["cur"] >= round(allv["avg"]) - 1): pos.append("due")
            if shots["ok"]: pos.append("shots decent")
            if key == "goals" and allv["cur"] >= 1: pos.append("missed last game")
            need = 4 if key == "goals" else 3
            verdict = "PASS" if flags else ("PLAY" if len(pos) >= need + 1 or (len(pos) >= need and "steady" in pos and "venue fits" in pos and "shots decent" in pos) else "WATCH")
            pr = best.get((pid, mkt))
            rec["stats"][key] = dict(verdict=verdict, flags=flags, pos=pos, all=allv, home=hv, away=av, price=(pr["price"] if pr else None), book=(pr["book"] if pr else None))
        out[pid] = rec
        allp.append(rec)
    L = [f"# Pattern read {day_s}", "Window: last 50 games, venue split applied after (same as the site). Droughts = games missed in a row.",
         "Red flags (PASS): long drought, weak venue split, broke a streak, scored last game (goals), hit last game but rarely repeats (assists/points).", ""]
    def line(r, k):
        s = r["stats"][k]; a = s["all"]; v = s["home"] if r["ha"] == "H" else s["away"]
        vtxt = f"{'home' if r['ha']=='H' else 'away'} {v['hits']}/{v['n']} (max miss {v['longest']})" if v else "venue n/a"
        sh = r["shots"]
        pr = f"{'+' if s['price']>0 else ''}{s['price']} {s['book']}" if s["price"] is not None else "no price"
        return (f"- {r['name']} {r['team']} vs {r['opp']} ({r['ha']}) line {r['line']} PP{r['pp'] or '-'} | {pr} | all {a['hits']}/{a['n']} max miss {a['longest']}, "
                f"since last {a['cur']} (every {a['avg']:.1f}), repeats {a['b2b']*100:.0f}% | {vtxt} | att L2 {sh['att2']:.1f} L4 {sh['att4']:.1f} vs L10 {sh['att10']:.1f} | "
                f"{', '.join(s['pos']) or '-'}{' | FLAGS: ' + '; '.join(s['flags']) if s['flags'] else ''}")
    for key, (label, mkt, lim) in STATS.items():
        pool = [r for r in allp if key in r["stats"]]
        for v in ("PLAY", "WATCH"):
            rows = [r for r in pool if r["stats"][key]["verdict"] == v and r["stats"][key]["price"] is not None]
            if key == "goals":
                rows = [r for r in rows if 195 <= r["stats"][key]["price"] <= 520]
            rows.sort(key=lambda r: -len(r["stats"][key]["pos"]))
            L.append(f"## {label} - {v} ({len(rows)})")
            L += [line(r, key) for r in rows[:14]] or ["- none"]
            L.append("")
        L.append(f"## {label} - PASS count {sum(1 for r in pool if r['stats'][key]['verdict']=='PASS')} of {len(pool)}")
        L.append("")
    os.makedirs("reports", exist_ok=True)
    open("reports/pattern_read.md", "w").write("\n".join(L) + "\n")
    json.dump(allp, open("reports/pattern_read.json", "w"), default=str)
    print("ok", len(allp))

if __name__ == "__main__":
    main()
