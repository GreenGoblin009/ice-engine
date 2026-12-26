#!/usr/bin/env python3
"""Grade the Method picks (picks/method_picks.json) from the NHL's final box scores.
Results go to picks/method_results.json as {date: {"Goals": {player_id: "hit"|"miss"}, ...}}.
A pick is graded only once its game is FINAL and the player is found in the box score; otherwise it stays open.
Re-uses the box-score lookup of tools/settle_picks.py. Nothing in method_picks.json is changed.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import settle_picks as sp  # noqa

PICKS, RES = "picks/method_picks.json", "picks/method_results.json"
STAT = {"Goals": "goals", "Assists": "assists", "Points": "points"}


def main():
    data = json.load(open(PICKS))
    res = json.load(open(RES)) if os.path.exists(RES) else {}
    cache, changed = {}, 0
    for day in data.get("days", []):
        d = day["date"]
        open_picks = [(lab, p) for lab, lst in day["picks"].items() for p in lst
                      if str(p["pid"]) not in res.get(d, {}).get(lab, {})]
        if not open_picks:
            continue
        games = sp.day_games(d, cache, sp.fetch)
        for lab, p in open_picks:
            state, box = sp.find_player(p["name"], p["team"], games)
            if state != "final":
                continue
            r = "hit" if box.get(STAT[lab], 0) >= 1 else "miss"
            res.setdefault(d, {}).setdefault(lab, {})[str(p["pid"])] = r
            changed += 1
            print(f"{d} {lab} {p['name']}: {r}")
    if changed:
        json.dump(res, open(RES, "w"), indent=1)
    print(f"{changed} Method pick(s) graded.")


if __name__ == "__main__":
    main()
