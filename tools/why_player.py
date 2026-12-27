"""Read-only: show exactly how the Method rules read one player today, and which rule stops him. Writes reports/why_player.md."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ice_engine_daily_pull as engine  # noqa
import slate_report as sr  # noqa
import stamkos_rules as R  # noqa

NAMES = [n.strip().lower() for n in os.environ.get("WHO", "Marchment").split(",") if n.strip()]
COLS = "player_id,game_id,season,game_date,home_road,goals,assists,points,sog,shot_attempts"


def main():
    day = engine.nhl_today(); ds = day.isoformat(); cs = int(engine.season_for(day))
    games = sr.select(f"games?season=eq.{cs}&game_date=eq.{ds}&game_type=eq.2&select=id,away,home")
    teams = {}
    for g in games:
        teams[g["away"]] = "R"; teams[g["home"]] = "H"
    lu = sr.select(f"daily_lineups?lineup_date=eq.{ds}&select=*&order=team.asc,list_order.asc")
    out = [f"# Why-player {ds}\n"]
    for nm in NAMES:
        rows = [l for l in lu if nm in str(l.get("player_name", "")).lower() and l["team"] in teams]
        if not rows:
            out.append(f"## {nm}\nnot in today's lineups\n"); continue
        l = rows[0]; pid = l["player_id"]
        logs = sr.select(f"player_game_logs?player_id=eq.{pid}&game_type=eq.2&select={COLS}&order=game_date.desc,game_id.desc")
        seen, prior = set(), []
        for r in logs:
            if r["game_id"] not in seen:
                seen.add(r["game_id"]); prior.append(r)
        ev = R.evaluate(prior, "goals", teams[l["team"]], cs)
        out.append(f"## {l.get('player_name')} {l['team']} ({teams[l['team']]}) slot {l.get('slot')} status {l.get('status')}")
        out.append(f"- games in log: {len(prior)}; last 12 goals (newest first): {[1 if (x['goals'] or 0) > 0 else 0 for x in prior[:12]]}")
        for k, v in ev["views"].items():
            out.append(f"- {k}: {json.dumps(v) if v else None}")
        out.append(f"- l20: {json.dumps(ev['l20'])}")
        out.append(f"- cycle: {json.dumps(ev['cyc'])}")
        out.append(f"- streak {ev['streak']} run10 {ev['run10']} cur {ev['cur']}")
        out.append(f"- base_ok {R.base_ok(ev)} recent_ok {R.recent_ok(ev)} l20_ok {R.l20_ok(ev, 'goals')} cycle_ok {R.cycle_ok(ev)} rest_ok {R.rest_ok(ev, 'goals')} is_pick {R.is_pick(ev, 'goals')}\n")
    os.makedirs("reports", exist_ok=True)
    open("reports/why_player.md", "w").write("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
