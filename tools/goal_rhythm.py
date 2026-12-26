"""Goal rhythm for today's slate: last 50 games, venue split, gap between goal games. Read-only. Writes reports/goal_rhythm.md"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ice_engine_daily_pull as engine  # noqa
import slate_report as sr  # noqa

COLS = "player_id,game_id,game_date,home_road,goals,shot_attempts,sog,toi"

def main():
    day = engine.nhl_today(); day_s = day.isoformat(); cur = int(engine.season_for(day))
    games = sr.select(f"games?season=eq.{cur}&game_date=eq.{day_s}&game_type=eq.2&select=id,away,home&order=id.asc")
    lineups = sr.select(f"daily_lineups?lineup_date=eq.{day_s}&select=*&order=team.asc,list_order.asc")
    odds = sr.select(f"player_odds?game_date=eq.{day_s}&side=eq.Over&market=eq.player_goal_scorer_anytime&select=player_id,line,book,price&order=player_name.asc,book.asc")
    best = {}
    for o in odds:
        if o["player_id"] and float(o["line"]) == 0.5 and (o["player_id"] not in best or o["price"] > best[o["player_id"]]["price"]):
            best[o["player_id"]] = o
    gm = {}
    for g in games:
        gm[g["away"]] = (g, False); gm[g["home"]] = (g, True)
    sk, seen = [], set()
    for l in lineups:
        if l["team"] in gm and l["status"] == "projected" and l["slot"] in ("line", "pair") and l["player_id"] and l["player_id"] not in seen and l["player_id"] in best:
            p = best[l["player_id"]]["price"]
            if 195 <= p <= 520:
                seen.add(l["player_id"]); sk.append(l)
    ids = [s["player_id"] for s in sk]
    fetch = lambda c: sr.select(f"player_game_logs?player_id=in.({','.join(map(str, c))})&game_type=eq.2&select={COLS}&order=game_date.desc,game_id.desc,player_id.asc")
    logs = {i: [] for i in ids}
    with ThreadPoolExecutor(4) as ex:
        for rows in ex.map(fetch, [ids[i:i+12] for i in range(0, len(ids), 12)]):
            sg = set()
            for r in rows:
                k = (r["player_id"], r["game_id"])
                if k not in sg:
                    sg.add(k); logs[r["player_id"]].append(r)
    res = []
    for l in sk:
        lg = [x for x in logs[l["player_id"]] if x["goals"] is not None][:50]
        if len(lg) < 40: continue
        g, home = gm[l["team"]]; opp = g["home"] if not home else g["away"]
        hit = [i for i, x in enumerate(lg) if x["goals"] > 0]   # 0 = most recent
        n = len(hit)
        if n < 8: continue
        gaps = [hit[i+1] - hit[i] for i in range(n-1)]            # games between goal games
        avg = len(lg) / n
        since = hit[0]                                             # games since last goal
        venue = "H" if home else "R"
        v = [x for x in lg if x["home_road"] == venue]
        vr = sum(1 for x in v if x["goals"] > 0)
        within3 = sum(1 for gp in gaps if gp <= 3) / max(1, len(gaps))
        longest = max(gaps + [since])
        pr = best[l["player_id"]]; price = pr["price"]
        be = 100 / (price + 100)
        shots = [x["sog"] for x in lg[:10] if x["sog"] is not None]
        att = [x["shot_attempts"] for x in lg[:10] if x["shot_attempts"] is not None]
        sg=[x["sog"] for x in lg if x["sog"] is not None]
        at=[x["shot_attempts"] for x in lg if x["shot_attempts"] is not None]
        sog5=sum(sg[:5])/max(1,len(sg[:5])); sogp=sum(sg[5:20])/max(1,len(sg[5:20]))
        att5=sum(at[:5])/max(1,len(at[:5])); attp=sum(at[5:20])/max(1,len(at[5:20]))
        hs=set(hit); cand=[i for i in hit if i>=1]; rep=sum(1 for i in cand if (i-1) in hs)/max(1,len(cand))
        res.append(dict(rep=rep,sog5=sog5,sogp=sogp,att5=att5,attp=attp,last3=[x["goals"] for x in lg[:3]],name=l["player_name"], team=l["team"], opp=opp, ha="H" if home else "A", n=n, tot=len(lg), rate=n/len(lg), avg=avg,
                        since=since, within3=within3, longest=longest, vr=vr, vn=len(v), price=price, book=pr["book"], be=be,
                        line=l["slot_number"], pp=l["pp_unit"], sog=sum(shots)/max(1,len(shots)), att=sum(att)/max(1,len(att)),
                        l5=sum(1 for x in lg[:5] if x["goals"] > 0), l10=sum(1 for x in lg[:10] if x["goals"] > 0)))
    out = [f"# Goal rhythm {day_s} (+190 to +520, last 50 games)", "since = games since last goal; avg gap = games per goal; within3 = share of goal gaps of 3 games or less", ""]
    mine=[r for r in res if r["since"]>=1 and r["longest"]<=7 and 200<=r["price"]<=500 and (r["sog5"]>=r["sogp"] or r["att5"]>=r["attp"])]
    mine.sort(key=lambda r:-(r["since"]/r["avg"]+0.3*(r["sog5"]-r["sogp"])))
    out.append("## YOUR CRITERIA: last game no goal, longest drought <=7, +200 to +500, shots L5 >= earlier")
    for r in mine:
        out.append(f"- {r['name']} {r['team']} vs {r['opp']} ({r['ha']}): since {r['since']} (goal every {r['avg']:.1f}) | {r['n']}/{r['tot']} | drought max {r['longest']} gaps<=3 {r['within3']*100:.0f}% | {'home' if r['ha']=='H' else 'away'} {r['vr']}/{r['vn']} | sog L5 {r['sog5']:.1f} vs {r['sogp']:.1f} | att L5 {r['att5']:.1f} vs {r['attp']:.1f} | back-to-back {r['rep']*100:.0f}% | L3 goals {r['last3']} | line {r['line']} PP{r['pp'] or '-'} | +{r['price']} {r['book']}")
    out.append("")
    for key, title in (("rate", "Highest goal rate in last 50 (priced +200 to +500)"), ("due", "Due: games since goal >= avg gap, consistent rhythm")):
        rows = res
        if key == "due":
            rows = [r for r in res if r["since"] >= round(r["avg"]) and r["within3"] >= .5]
            rows.sort(key=lambda r: -r["within3"])
        else:
            rows = sorted(rows, key=lambda r: -(r["rate"] - r["be"]))[:22]
        out.append(f"## {title}")
        for r in rows:
            out.append(f"- {r['name']} {r['team']} vs {r['opp']} ({r['ha']}) [b2b {r['rep']*100:.0f}%]: {r['n']}/{r['tot']} goals ({r['rate']*100:.0f}% vs {r['be']*100:.0f}% break-even) | goal every {r['avg']:.1f} g | "
                       f"since last {r['since']} | gaps<=3 {r['within3']*100:.0f}% | longest drought {r['longest']} | {'home' if r['ha']=='H' else 'away'} {r['vr']}/{r['vn']} | "
                       f"L5 {r['l5']}/5 L10 {r['l10']}/10 | line {r['line']} PP{r['pp'] or '-'} | att {r['att']:.1f} sog {r['sog']:.1f} | +{r['price']} {r['book']}")
        out.append("")
    os.makedirs("reports", exist_ok=True)
    open("reports/goal_rhythm.md", "w").write("\n".join(out) + "\n")
    print("ok", len(res))

if __name__ == "__main__":
    main()
