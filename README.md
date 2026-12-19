# MKA Boys Basketball Analytics Platform

Open-source release of the Montclair Kimberley Academy (MKA) Boys Basketball analytics platform.

> **Dataset Status:** No game datasets are published yet. This repository will be updated every couple of weeks as new games are charted during the 2026–27 season.

## Analytics Supported

- **8-interval regulation tracking:** Q1–Q4 split into 4-minute intervals (0–4 and 4–8 minutes per quarter) synced to game film.
- **Pass-to-shot & shot tracking:** Court coordinates, offensive phase (half-court vs. transition), play action (Drive and Kick, Pick and Roll, Cut to Basket, etc.), defensive coverage, shot type/style, and separate free-throw logging.
- **Dean Oliver's Four Factors:** Side-by-side eFG%, TOV%, ORB%, and FT Rate for MKA and opponents.
- **Team Efficiency Ratings:** Estimated possessions, Offensive Rating (ORtg), Defensive Rating (DRtg), and Net Rating per 100 possessions.
- **Expected Points (xP):** Location-based expected points for field-goal attempts (excluding free throws).
- **Hollinger Game Score:** Individual player efficiency calculated directly from logged box-score actions without requiring minutes or league totals.

## Included Files

- `basketball_analytics.py` — Standalone Python analytics engine that aggregates all charted games in `data/games/`.
- `data/README.md` — Game JSON schema and bi-weekly update workflow.
- `requirements.txt` — Python dependencies.
- `LICENSE` — MIT License.

## Run

```bash
python -m pip install -r requirements.txt
python basketball_analytics.py
```

Once charted game JSON files are added to `data/games/`, re-running `python basketball_analytics.py` automatically outputs season box scores, Four Factors, ORtg/DRtg, xP, and player Game Scores.
