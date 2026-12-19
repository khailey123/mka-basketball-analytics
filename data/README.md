# Basketball Dataset Folder (Updated Bi-Weekly)

No game datasets are published yet. As MKA Boys Basketball games are charted on the MKA Analytics platform, exported game JSON files will be added to `data/games/` every couple of weeks (for example: `data/games/2026-12-18_saddle-river-day.json`).

## Expected Game JSON Schema

Each file in `data/games/*.json` follows the `BasketballDocument` schema exported by the MKA Analytics API (`GET /api/basketball/games/:gameId`):

```json
{
  "gameId": 66,
  "revision": 12,
  "mkaFirstHalfBasket": "right",
  "mkaSecondHalfBasket": "left",
  "complete": true,
  "intervals": [{ "segment": 0, "start": 10, "end": 250 }],
  "minutes": [],
  "events": [
    {
      "id": "uuid",
      "segment": 0,
      "team": "mka",
      "kind": "shot",
      "playerNumber": 10,
      "x": 85.0,
      "y": 25.0,
      "basket": "right",
      "videoTimestamp": 42.5,
      "result": "made",
      "shotType": "layup",
      "coverage": "open",
      "hand": "right",
      "points": 2,
      "phase": "half_court",
      "action": "drive_kick",
      "passerNumber": 4,
      "passX": 68.0,
      "passY": 12.0,
      "subtype": "assisted"
    }
  ]
}
```
