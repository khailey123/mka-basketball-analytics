#!/usr/bin/env python3
"""MKA Boys Basketball Analytics engine (Box Score, Four Factors, ORtg/DRtg, xP, Hollinger Game Score)."""
import json
import math
from pathlib import Path

GAMES_DIR = Path(__file__).parent / "data" / "games"


def expected_points(event: dict) -> float:
    if event.get("kind") != "shot":
        return 0.0
    if event.get("points") == 3:
        return 3.0 * 0.366
    x, y = event.get("x"), event.get("y")
    if x is None or y is None:
        return 0.0
    hoop_x = 5.25 if event.get("basket") == "left" else 88.75
    dist = math.hypot(x - hoop_x, y - 25.0)
    if dist <= 4.0:
        return 2.0 * 0.655
    if dist <= 14.0:
        return 2.0 * 0.435
    return 2.0 * 0.405


def hollinger_game_score(box: dict) -> float:
    return round(
        box["pts"]
        + 0.4 * box["fgm"]
        - 0.7 * box["fga"]
        - 0.4 * (box["fta"] - box["ftm"])
        + 0.7 * box["orb"]
        + 0.3 * box["drb"]
        + box["stl"]
        + 0.7 * box["ast"]
        + 0.7 * box["blk"]
        - 0.4 * box["pf"]
        - box["tov"],
        2,
    )


def empty_box() -> dict:
    return {k: 0 for k in ("pts", "fgm", "fga", "three_m", "three_a", "ftm", "fta", "orb", "drb", "ast", "stl", "blk", "tov", "pf")} | {"xp": 0.0}


def apply_event(box: dict, ev: dict):
    kind = ev.get("kind")
    if kind == "shot":
        box["fga"] += 1
        if ev.get("points") == 3:
            box["three_a"] += 1
        if ev.get("result") == "made":
            box["fgm"] += 1
            box["pts"] += int(ev.get("points", 2))
            if ev.get("points") == 3:
                box["three_m"] += 1
        box["xp"] += expected_points(ev)
        if ev.get("subtype") == "assisted" and ev.get("result") == "made":
            box["ast"] += 1
    elif kind == "free_throw":
        box["fta"] += 1
        if ev.get("result") == "made":
            box["ftm"] += 1
            box["pts"] += 1
    elif kind == "offensive_rebound":
        box["orb"] += 1
    elif kind == "defensive_rebound":
        box["drb"] += 1
    elif kind == "assist":
        box["ast"] += 1
    elif kind == "steal":
        box["stl"] += 1
    elif kind == "block":
        box["blk"] += 1
    elif kind == "turnover":
        box["tov"] += 1
        if ev.get("subtype") == "offensive_foul":
            box["pf"] += 1
    elif kind == "foul":
        box["pf"] += 1


def team_factors(box: dict, opp_box: dict) -> dict:
    poss = max(0.0, box["fga"] + 0.44 * box["fta"] - box["orb"] + box["tov"])
    efg = (box["fgm"] + 0.5 * box["three_m"]) / box["fga"] if box["fga"] else None
    tov_pct = box["tov"] / (box["fga"] + 0.44 * box["fta"] + box["tov"]) if (box["fga"] + box["fta"] + box["tov"]) else None
    orb_pct = box["orb"] / (box["orb"] + opp_box["drb"]) if (box["orb"] + opp_box["drb"]) else None
    ft_rate = box["ftm"] / box["fga"] if box["fga"] else None
    return {
        "possessions_est": round(poss, 1),
        "efg_pct": round(100.0 * efg, 1) if efg is not None else None,
        "tov_pct": round(100.0 * tov_pct, 1) if tov_pct is not None else None,
        "orb_pct": round(100.0 * orb_pct, 1) if orb_pct is not None else None,
        "ft_rate": round(ft_rate, 3) if ft_rate is not None else None,
    }


def main():
    files = sorted(GAMES_DIR.glob("*.json"))
    if not files:
        print("No basketball game datasets found in data/games/ yet.")
        print("Add exported game JSON files (see data/README.md) and re-run to compute Four Factors, ORtg/DRtg, xP, and Game Score.")
        return

    mka, opp = empty_box(), empty_box()
    players = {}
    for path in files:
        doc = json.loads(path.read_text())
        for ev in doc.get("events", []):
            target = mka if ev.get("team") == "mka" else opp
            apply_event(target, ev)
            if ev.get("team") == "mka" and ev.get("playerNumber") is not None:
                pnum = str(ev["playerNumber"])
                players.setdefault(pnum, empty_box())
                apply_event(players[pnum], ev)

    mka_f = team_factors(mka, opp)
    opp_f = team_factors(opp, mka)
    shared_poss = (mka_f["possessions_est"] + opp_f["possessions_est"]) / 2.0
    print(json.dumps({
        "games": len(files),
        "mka": {**mka, "xp": round(mka["xp"], 2), **mka_f, "ortg": round(100.0 * mka["pts"] / shared_poss, 1) if shared_poss else None},
        "opponent": {**opp, "xp": round(opp["xp"], 2), **opp_f, "ortg": round(100.0 * opp["pts"] / shared_poss, 1) if shared_poss else None},
        "players": {k: {**v, "xp": round(v["xp"], 2), "game_score": hollinger_game_score(v)} for k, v in sorted(players.items())},
    }, indent=2))


if __name__ == "__main__":
    main()
