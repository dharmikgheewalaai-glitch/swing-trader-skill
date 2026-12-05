# Swing Trading Skill Pack for Claude

Same philosophy as the day-trading pack — free public data only, paper trading default, shared `trader/` folder — but tuned for multi-day to multi-week holds.

## Skills in this pack

| Skill              | Role |
|--------------------|------|
| **swing-trading**  | Orchestrator + daily/weekly helpers + Indian .NS/.BO rule |
| **swing-scanner**  | Trend / SMA / 20-day breakout / relative-volume scanner |
| **swing-entry-exit** | Structural entry, stop, multi-R targets |
| **swing-risk**     | Position sizing (default 1 % risk) |
| **swing-replay**   | Daily/weekly bar-by-bar practice |

## Reuse from the day-trading pack

These existing skills work unchanged for swing ideas:

- news-monitor
- earnings-watch
- congress-tracker
- price-alerts
- order-ticket (still paper-only and confirmation-gated)

## Indian symbols

Identical rule: plain name → try `SYMBOL.NS` first, then `SYMBOL.BO`.

```bash
python3 swing-trading/scripts/scan.py RELIANCE TCS NSDL
python3 swing-trading/scripts/yahoo_chart.py NSDL 1d 6mo
```

## Quick start

```bash
python3 swing-trading/scripts/trader_paths.py
python3 swing-trading/scripts/scan.py RELIANCE TCS INFY NSDL
python3 swing-trading/scripts/scan.py RELIANCE --weekly
```

Then in conversation:

- “Scan for swing setups on these names”
- “Plan a swing long on RELIANCE with stop under the recent swing low”
- “Size it for 1 % risk on a ₹10 Lakh account”
- “Build the paper ticket”

Outputs land in the same shared `trader/` directory used by the day-trading pack so both styles can coexist.
