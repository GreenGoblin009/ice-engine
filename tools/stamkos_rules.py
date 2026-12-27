"""
Ice Engine - Stamkos rules (shared by the daily Method picks and the backtest).
The user's read: a player whose longest dry spell never runs past his own rhythm, at tonight's venue and overall,
over the last 50 games AND this season, coming off a miss, with decent recent shot volume.
All inputs are games BEFORE the one being picked. `prior` is newest first.
"""
import math

MIN_RATE = {"goals": 0.28, "assists": 0.35, "points": 0.55}   # a 'perfect' view also needs a real scoring rate


def view(vals, min_rate):
    n = len(vals)
    hit = [i for i, x in enumerate(vals) if x]
    if n < 15 or len(hit) < 4:
        return None
    gaps = [hit[i + 1] - hit[i] - 1 for i in range(len(hit) - 1)]
    longest = max(gaps + [hit[0], n - 1 - hit[-1]])      # games missed in a row
    avg = n / len(hit)
    cap = math.ceil(1.5 * avg)                            # Stamkos at home: avg gap 2.0 -> cap 3
    hs = set(hit)
    cand = [i for i in hit if i >= 1]
    b2b = sum(1 for i in cand if (i - 1) in hs) / max(1, len(cand))
    rate = len(hit) / n
    return dict(n=n, h=len(hit), rate=rate, cur=hit[0], longest=longest, avg=avg, cap=cap, b2b=b2b,
                ok=(longest <= cap and rate >= min_rate))


def _mean(a):
    return sum(a) / len(a) if a else 0.0


def evaluate(prior, stat, venue, season):
    """venue: 'H' or 'R' for the game being picked. Returns the read for that player and stat."""
    mr = MIN_RATE[stat]

    def vals(rows):
        return [1 if x[stat] > 0 else 0 for x in rows if x.get(stat) is not None]

    l50 = prior[:50]
    sn = [x for x in prior if x.get("season") == season]
    ven = lambda rows: [x for x in rows if x.get("home_road") == venue]
    views = {"L50 all": view(vals(l50), mr), "L50 venue": view(vals(ven(l50)), mr),
             "Season all": view(vals(sn), mr), "Season venue": view(vals(ven(sn)), mr)}
    att = [x["shot_attempts"] for x in prior if x.get("shot_attempts") is not None]
    sog = [x["sog"] for x in prior if x.get("sog") is not None]
    a2, a4, a10, s4, s10 = _mean(att[:2]), _mean(att[:4]), _mean(att[:10]), _mean(sog[:4]), _mean(sog[:10])
    shots_ok = a4 >= 0.9 * a10 and a4 >= 3.0
    v = views["L50 all"]
    okc = sum(1 for x in views.values() if x and x["ok"])
    avail = sum(1 for x in views.values() if x)
    cur = v["cur"] if v else None
    atcap = bool(v) and cur >= 1 and cur >= (views["L50 venue"] or v)["cap"] - 1
    l20 = view(vals(prior[:20]), mr)
    # cycle: a lower scorer whose goals still come at steady gaps (Marchment, about every 4 games)
    cyc = None
    s50 = vals(l50)
    ch = [i for i, x in enumerate(s50) if x]
    if stat == "goals" and len(s50) >= 40 and len(ch) >= 8:
        cg = [ch[i + 1] - ch[i] - 1 for i in range(len(ch) - 1)]
        cm = _mean(cg)
        cv = (_mean([(g - cm) ** 2 for g in cg]) ** 0.5) / cm if cm > 0 else 9
        crate = len(ch) / len(s50)
        ccap = math.ceil(1.5 * len(s50) / len(ch))
        clong = max(cg + [ch[0], len(s50) - 1 - ch[-1]])
        cyc = dict(h=len(ch), n=len(s50), rate=crate, longest=clong, cap=ccap, gap=round(cm + 1, 1), cv=round(cv, 2),
                   ok=(CYCLE_MIN_RATE <= crate < MIN_RATE["goals"] and cv <= CYCLE_MAX_CV and clong <= ccap))
    v10 = vals(prior[:10])
    streak = 0
    for x in vals(prior[:20]):
        if not x:
            break
        streak += 1
    run10 = r = 0
    for x in v10:
        r = r + 1 if x else 0
        run10 = max(run10, r)
    return dict(cyc=cyc, streak=streak, run10=run10, l20=l20, views=views, okc=okc, avail=avail, cur=cur, b2b=(v["b2b"] if v else None), shots_ok=shots_ok,
                sog_ok=s4 >= 2.0, a2=a2, a4=a4, a10=a10, s4=s4, s10=s10, atcap=atcap)


def base_ok(ev):
    """Perfect-look gate: venue view perfect, and perfect in all but at most one available view."""
    vw = ev["views"]
    if not (vw["L50 all"] and vw["L50 venue"]):
        return False
    return vw["L50 venue"]["ok"] and ev["okc"] >= max(2, ev["avail"] - 1)


CYCLE_MIN_RATE, CYCLE_MAX_CV = 0.20, 0.60   # steady-gap goal scorers below the normal 28% floor
STREAK_MAX, RUN10_MAX = 3, 5   # hits in a row: current streak 3+, or a run of 5+ inside the last 10
L20_MIN = {"goals": 0.50, "assists": 0.60, "points": 0.70}   # last-20 route needs clearly hot form


def l20_ok(ev, stat):
    """Recent-form gate: last 20 games (all games) is itself a perfect look - decent rate, no drought past his rhythm."""
    v = ev.get("l20")
    return bool(v) and v["ok"] and v["rate"] >= L20_MIN[stat]


def recent_ok(ev):
    """No fresh drought: the last 20 games can't hold a miss run longer than his own rhythm allows."""
    v = ev.get("l20")
    return v is None or v["longest"] <= v["cap"]


def cycle_ok(ev):
    c = ev.get("cyc")
    return bool(c) and c["ok"]


def rest_ok(ev, stat):
    """Last-game rule. Goals: must have missed last game. Assists/points: skip a player who just hit
    and rarely repeats (back-to-back under 45%)."""
    if ev["cur"] is None:
        return False
    if ev.get("streak", 0) >= STREAK_MAX or ev.get("run10", 0) >= RUN10_MAX:
        return False        # a bunch of hits in a row = just hot, no readable pattern (Celebrini)
    if stat == "goals":
        return ev["cur"] >= 1
    return not (ev["cur"] == 0 and ev["b2b"] < 0.45)


def is_pick(ev, stat):
    return ((base_ok(ev) and recent_ok(ev)) or l20_ok(ev, stat) or cycle_ok(ev)) and rest_ok(ev, stat)


def score(ev):
    return ev["okc"] * 2 + (1 if ev["shots_ok"] else 0) + (1 if ev["sog_ok"] else 0) + (1 if ev["atcap"] else 0)
