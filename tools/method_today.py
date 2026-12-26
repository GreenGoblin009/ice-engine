"""
Ice Engine - Method check for today's slate (same five checks as the Method tab and method_backtest.py).
Read-only. Needs SUPABASE_URL and SUPABASE_KEY. Writes reports/method_today.md
"""
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ice_engine_daily_pull as engine  # noqa: E402
import slate_report as sr  # noqa: E402

BAR = {"Points": 5, "Assists": 4, "Goals": 3}
COL = {"Points": "points", "Assists": "assists", "Goals": "goals"}
MKT = {"Points": "player_points", "Assists": "player_assists", "Goals": "player_goal_scorer_anytime"}
COLS = "player_id,game_id,season,game_date,home_road,goals,assists,points,sog,shot_attempts,toi"


def main():
    day = engine.nhl_today()
    day_s = day.isoformat()
    cur = int(engine.season_for(day))
    games = sr.select(f"games?season=eq.{cur}&game_date=eq.{day_s}&game_type=eq.2&select=id,game_date,start_time_utc,away,home"
                      f"&order=start_time_utc.asc,id.asc")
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
        gm[g["away"]] = (g, False)
        gm[g["home"]] = (g, True)
    skaters, seen = [], set()
    for l in lineups:
        if l["team"] in gm and l["status"] == "projected" and l["slot"] in ("line", "pair") and l["player_id"] and l["player_id"] not in seen:
            seen.add(l["player_id"])
            skaters.append(l)
    ids = [s["player_id"] for s in skaters]
    chunks = [ids[i:i + 12] for i in range(0, len(ids), 12)]
    fetch = lambda c: sr.select(f"player_game_logs?player_id=in.({','.join(map(str, c))})&game_type=eq.2&select={COLS}"
                                f"&order=game_date.desc,game_id.desc,player_id.asc")
    logs = {i: [] for i in ids}
    with ThreadPoolExecutor(4) as ex:
        for rows in ex.map(fetch, chunks):
            seen_g = set()
            for r in rows:
                k = (r["player_id"], r["game_id"])
                if k not in seen_g:
                    seen_g.add(k)
                    logs[r["player_id"]].append(r)

    out = [f"# Method check for {day_s}", f"Lineups: {max((l['updated_at'] for l in lineups), default='-')}",
           "Checks: 1 pattern ALL, 2 pattern at tonight's venue, 3 shot attempts L10, 4 line (ice-time proxy), 5 ice time holding. Goals count 3-5 only.", ""]
    for stat in ("Points", "Assists", "Goals"):
        bar, col, goals = BAR[stat], COL[stat], stat == "Goals"
        top = 3 if goals else 5
        found = []
        for l in skaters:
            lg = [x for x in logs[l["player_id"]] if x[col] is not None]
            if len(lg) < 20:
                continue
            g, home = gm[l["team"]]
            isd = (players.get(l["player_id"]) or {}).get("pos") == "D"
            v = [1 if x[col] > 0.5 else 0 for x in lg]
            l10, l20 = sum(v[:10]), sum(v[:20])
            vs = [1 if x[col] > 0.5 else 0 for x in lg if x["home_road"] == ("H" if home else "R")][:10]
            at = [x["shot_attempts"] for x in lg[:10] if x["shot_attempts"] is not None]
            toi = [sr.toi_min(x["toi"]) for x in lg if x["toi"]]
            t10, t5, t20 = sum(toi[:10]) / max(1, len(toi[:10])), sum(toi[:5]) / max(1, len(toi[:5])), sum(toi[:20]) / max(1, len(toi[:20]))
            c = [l10 >= bar and l20 >= 2 * bar - 1, len(vs) >= 6 and sum(vs) / len(vs) >= bar / 10,
                 len(at) >= 8 and sum(at) / len(at) >= (4.0 if isd else 4.5), t10 >= (21 if isd else 15.5), t5 >= t20]
            n = (c[2] + c[3] + c[4]) if goals else sum(c)
            if n < top - (0 if goals else 1):
                continue
            pr = best.get((l["player_id"], MKT[stat]))
            opp = g["home"] if not home else g["away"]
            found.append((n, pr["price"] if pr else -9999, f"- {l['player_name']} {l['team']} vs {opp} ({'H' if home else 'A'}): {n}/{top} "
                          f"[pat {l10}/10 {l20}/20 | venue {sum(vs)}/{len(vs)} | att {sum(at) / max(1, len(at)):.1f} | "
                          f"line {l['slot_number']} {t10:.1f}min PP{l['pp_unit'] or '-'} | toi5 {t5:.1f} vs {t20:.1f}] "
                          f"{(sr.fmt_odds(pr['price']) + ' ' + pr['book']) if pr else 'no price'}"))
        found.sort(key=lambda r: (-r[0], -r[1]))
        out.append(f"## {stat} ({'all 3' if goals else '4+ of 5'}): {len(found)} players")
        out += [r[2] for r in found] or ["- none"]
        out.append("")
    os.makedirs("reports", exist_ok=True)
    open("reports/method_today.md", "w").write("\n".join(out) + "\n")
    print("\n".join(out[:6]))


if __name__ == "__main__":
    main()
