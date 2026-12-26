"""Stamkos match (report only): who has the 'perfect' goal look tonight. Writes reports/stamkos_match.md"""
import math, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ice_engine_daily_pull as engine  # noqa
import slate_report as sr  # noqa

COLS = "player_id,game_id,season,game_date,home_road,goals,sog,shot_attempts"

def sc(v):
    n = len(v); hit = [i for i, x in enumerate(v) if x]
    if n < 15 or len(hit) < 4: return None
    gaps = [hit[i+1]-hit[i]-1 for i in range(len(hit)-1)]
    longest = max(gaps + [hit[0], n-1-hit[-1]])
    avg = n/len(hit); cap = math.ceil(1.5*avg)
    return dict(n=n, h=len(hit), rate=len(hit)/n, cur=hit[0], longest=longest, avg=avg, cap=cap, ok=(longest <= cap and len(hit)/n >= .28))

def mean(a): return sum(a)/len(a) if a else 0.0

def main():
    day = engine.nhl_today(); ds = day.isoformat(); cs = int(engine.season_for(day))
    games = sr.select(f"games?season=eq.{cs}&game_date=eq.{ds}&game_type=eq.2&select=id,away,home&order=id.asc")
    lineups = sr.select(f"daily_lineups?lineup_date=eq.{ds}&select=*&order=team.asc,list_order.asc")
    odds = sr.select(f"player_odds?game_date=eq.{ds}&side=eq.Over&market=eq.player_goal_scorer_anytime&select=player_id,line,book,price&order=player_name.asc,book.asc")
    best = {}
    for o in odds:
        if o["player_id"] and float(o["line"]) == .5 and (o["player_id"] not in best or o["price"] > best[o["player_id"]]["price"]): best[o["player_id"]] = o
    gm = {}
    for g in games: gm[g["away"]] = (g, False); gm[g["home"]] = (g, True)
    sk, seen = [], set()
    for l in lineups:
        if l["team"] in gm and l["status"] == "projected" and l["slot"] in ("line", "pair") and l["player_id"] and l["player_id"] not in seen:
            seen.add(l["player_id"]); sk.append(l)
    ids = [s["player_id"] for s in sk]
    fetch = lambda c: sr.select(f"player_game_logs?player_id=in.({','.join(map(str, c))})&game_type=eq.2&select={COLS}&order=game_date.desc,game_id.desc,player_id.asc")
    logs = {i: [] for i in ids}
    with ThreadPoolExecutor(4) as ex:
        for rows in ex.map(fetch, [ids[i:i+12] for i in range(0, len(ids), 12)]):
            sg = set()
            for r in rows:
                k = (r["player_id"], r["game_id"])
                if k not in sg: sg.add(k); logs[r["player_id"]].append(r)
    res = []
    for l in sk:
        lg = [x for x in logs[l["player_id"]] if x["goals"] is not None]
        if len(lg) < 30: continue
        g, home = gm[l["team"]]; opp = g["home"] if not home else g["away"]; hr = "H" if home else "R"
        l50 = lg[:50]; ssn = [x for x in lg if x["season"] == cs]
        views = {}
        for nm, rows in (("L50", l50), ("Season", ssn)):
            views[f"{nm} all"] = sc([1 if x["goals"] > 0 else 0 for x in rows])
            views[f"{nm} {'home' if home else 'away'}"] = sc([1 if x["goals"] > 0 else 0 for x in rows if x["home_road"] == hr])
        if not views["L50 all"]: continue
        okc = sum(1 for v in views.values() if v and v["ok"])
        avail = sum(1 for v in views.values() if v)
        att = [x["shot_attempts"] for x in lg if x["shot_attempts"] is not None]; sog = [x["sog"] for x in lg if x["sog"] is not None]
        a2, a4, a10, s4, s10 = mean(att[:2]), mean(att[:4]), mean(att[:10]), mean(sog[:4]), mean(sog[:10])
        shot = (1 if a4 >= .9*a10 and a4 >= 3.0 else 0) + (1 if s4 >= 2.0 else 0)
        v0 = views[f"L50 {'home' if home else 'away'}"] or views["L50 all"]
        cur = (views["L50 all"] or v0)["cur"]
        atcap = bool(v0) and cur >= 1 and cur >= v0["cap"] - 1
        pr = best.get(l["player_id"])
        score = okc*2 + shot + (1 if atcap else 0)
        res.append(dict(name=l["player_name"], team=l["team"], opp=opp, ha="H" if home else "A", line=l["slot_number"], pp=l["pp_unit"], views=views, okc=okc, avail=avail,
                        shot=shot, a2=a2, a4=a4, a10=a10, s4=s4, s10=s10, cur=cur, atcap=atcap, score=score, price=(pr["price"] if pr else None), book=(pr["book"] if pr else "")))
    def txt(r):
        vs = " | ".join(f"{k}: {v['h']}/{v['n']} max miss {v['longest']}{'✓' if v['ok'] else '✗'}" for k, v in r["views"].items() if v)
        pr = f"{'+' if r['price']>0 else ''}{r['price']} {r['book']}" if r["price"] is not None else "no price"
        return (f"- {r['name']} {r['team']} vs {r['opp']} ({r['ha']}) line {r['line']} PP{r['pp'] or '-'} | {pr} | perfect in {r['okc']}/{r['avail']} views | since last goal {r['cur']}"
                f"{' (at his cap)' if r['atcap'] else ''} | {vs} | att L2 {r['a2']:.1f} L4 {r['a4']:.1f} L10 {r['a10']:.1f}, sog L4 {r['s4']:.1f} L10 {r['s10']:.1f}")
    L = [f"# Stamkos match {ds}", "Perfect view = longest miss run <= 1.5x the player's average gap (Stamkos at home: gap 2.0, cap 3) and goal rate >= 28%. Views: last 50 and this season, all games and tonight's venue.", ""]
    stam = [r for r in res if r["name"] == "Steven Stamkos"]
    if stam: L += ["## Reference: Stamkos", txt(stam[0]), ""]
    elig = [r for r in res if r["cur"] >= 1 and r["okc"] >= 2]
    elig.sort(key=lambda r: (-r["score"], -(r["price"] or -999)))
    L.append(f"## Best matches (missed last game, perfect in 2+ views): {len(elig)}")
    L += [txt(r) for r in elig[:20]] or ["- none"]
    L += ["", "## Same look but scored last game (not your type)"]
    L += [txt(r) for r in sorted([r for r in res if r["cur"] == 0 and r["okc"] >= 3], key=lambda r: -r["score"])[:6]] or ["- none"]
    os.makedirs("reports", exist_ok=True); open("reports/stamkos_match.md", "w").write("\n".join(L) + "\n"); print("ok", len(res))

if __name__ == "__main__": main()
