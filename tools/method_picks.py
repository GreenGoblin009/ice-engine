"""
Ice Engine - Method picks (daily). Applies the Stamkos rules (tools/stamkos_rules.py) to every skater on today's slate,
for goals, assists and points, and writes the picks to picks/method_picks.json for the Method tab.
Needs SUPABASE_URL and SUPABASE_KEY. Does not overwrite today's picks unless lineups and prices are in.
"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ice_engine_daily_pull as engine  # noqa
import slate_report as sr  # noqa
import stamkos_rules as R  # noqa

COLS = "player_id,game_id,season,game_date,home_road,goals,assists,points,sog,shot_attempts"
MARKET = {"goals": "player_goal_scorer_anytime", "assists": "player_assists", "points": "player_points"}
LABEL = {"points": "Points", "goals": "Goals", "assists": "Assists"}
MIN_PRICE = -130     # user rule: every line is -130 or better (best price across books)
OUT = "picks/method_picks.json"
LAYOFF_DAYS = 14      # a gap this long between games = injury layoff
MIN_BACK = 5          # games needed since a layoff before the pattern means anything again


def layoff(prior, today):
    """(days since last game, games played since the most recent layoff or None). prior is newest first."""
    ds = [date.fromisoformat(str(x["game_date"])[:10]) for x in prior[:15]]
    off = (today - ds[0]).days
    since = None
    for i in range(len(ds) - 1):
        if (ds[i] - ds[i + 1]).days >= LAYOFF_DAYS:
            since = i + 1
            break
    return off, since


def main():
    day = engine.nhl_today(); ds = day.isoformat(); cs = int(engine.season_for(day))
    games = sr.select(f"games?season=eq.{cs}&game_date=eq.{ds}&game_type=eq.2&select=id,away,home&order=id.asc")
    lineups = sr.select(f"daily_lineups?lineup_date=eq.{ds}&select=*&order=team.asc,list_order.asc")
    odds = sr.select(f"player_odds?game_date=eq.{ds}&side=eq.Over&select=player_id,market,line,book,price&order=player_name.asc,market.asc,book.asc")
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
    if len(sk) < 30:
        print(f"Not enough data yet (skaters {len(sk)}, prices {len(best)}); leaving picks as they are.")
        return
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
    picks = {}
    for stat, label in LABEL.items():
        found = []
        for l in sk:
            prior = logs[l["player_id"]]
            if len(prior) < 30:
                continue
            pr = best.get((l["player_id"], MARKET[stat]))
            if not pr or pr["price"] < MIN_PRICE:
                continue
            off, back = layoff(prior, day)
            ret = off >= LAYOFF_DAYS or (back is not None and back < MIN_BACK)   # returning from injury: shown with a tick, kept out of auto picks
            g, home = gm[l["team"]]
            ev = R.evaluate(prior, stat, "H" if home else "R", cs)
            if not R.is_pick(ev, stat):
                continue
            vw = ev["views"]
            st = stat
            l50 = [x for x in prior[:50] if x.get(st) is not None]
            glog = "".join(("H" if x.get("home_road") == "H" else "R") + ("1" if x[st] > 0 else "0") for x in l50)   # newest first
            nsea = sum(1 for x in l50 if x.get("season") == cs)
            v50, va, sv = vw["L50 venue"], vw["L50 all"], (vw["Season venue"] or vw["Season all"])
            l20 = ev["l20"]
            via20 = not R.base_ok(ev) and not (ev.get("cyc") and ev["cyc"]["ok"])                      # qualified on the last-20 look only
            z = lambda v, k: (v[k] if v else None)
            # every view the pattern shows up in: key, hits, games, longest miss run, rate (tonight's venue = Home/Away)
            tv = []
            for key, v in (("L50V", vw["L50 venue"]), ("L50A", vw["L50 all"]), ("SV", vw["Season venue"]), ("SA", vw["Season all"]),
                           ("L20", l20 if R.l20_ok(ev, stat) else None)):
                if v and (v["ok"] or key == "L20"):
                    tv.append(dict(k=key, h=v["h"], n=v["n"], long=v["longest"], rate=round(v["rate"], 3)))
            cy = ev.get("cyc")
            if cy and cy["ok"] and not R.base_ok(ev):
                tv.append(dict(k="CY", h=cy["h"], n=cy["n"], long=cy["longest"], rate=round(cy["rate"], 3), gap=cy["gap"]))
            pv = max(tv, key=lambda t: (t["rate"], t["n"]))["k"] if tv else None   # best-looking view (highest hit rate)   # the strongest look = where the screen opens
            found.append((ev["okc"], (v50 or l20)["rate"], dict(
                pid=l["player_id"], name=l["player_name"], team=l["team"], opp=(g["home"] if not home else g["away"]), home=home,
                slot=l["slot"], snum=l["slot_number"], pp=l["pp_unit"], price=(pr["price"] if pr else None), book=(pr["book"] if pr else None),
                vh=z(v50, "h"), vn=z(v50, "n"), vlong=z(v50, "longest"), ah=z(va, "h"), an=z(va, "n"), along=z(va, "longest"),
                sh=z(sv, "h"), sn=z(sv, "n"), slong=z(sv, "longest"),
                tv=tv, pv=pv, th=z(l20, "h"), tn=z(l20, "n"), tlong=z(l20, "longest"), via20=via20, cur=ev["cur"], b2b=round(ev["b2b"], 2),
                okc=ev["okc"], avail=ev["avail"], a4=round(ev["a4"], 1), a10=round(ev["a10"], 1), s4=round(ev["s4"], 1), s10=round(ev["s10"], 1),
                shots=ev["shots_ok"], glog=glog, nsea=nsea, ret=ret, off=off, back=back, last=str(prior[0]["game_date"])[:10])))
        found.sort(key=lambda t: (-t[0], -t[1]))
        picks[label] = [f[2] for f in found]
        print(label, len(found), "picks;", ", ".join(p["name"] for p in picks[label][:5]))
    data = {"days": []}
    if os.path.exists(OUT):
        try:
            data = json.load(open(OUT))
        except Exception:
            pass
    days = [d for d in data.get("days", []) if d.get("date") != ds]
    days.append({"date": ds, "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"), "picks": picks})
    data["days"] = sorted(days, key=lambda d: d["date"])[-60:]
    os.makedirs("picks", exist_ok=True)
    json.dump(data, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
