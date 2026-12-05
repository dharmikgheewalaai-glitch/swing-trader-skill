---
name: swing-trading
description: Swing-trading skill pack for multi-day to multi-week holds using free public data only (Yahoo Finance daily/weekly charts, NSE/BSE via .NS/.BO, SEC EDGAR, House/Senate disclosures). Use when the user wants to scan for swing setups, plan multi-day entries and exits, size positions with wider stops, replay past swings, or paper-trade swing ideas. Paper trading is the default. Outputs go into the shared trader/ folder so steps can chain. Follows Market-Research → Trade-Planning → Trade-Safety workflow adapted for swing timeframes.
---

# Swing Trading Skill Pack

Parallel pack to the day-trading skills, tuned for holds of several days to a few weeks.

## Core differences from day-trading

| Aspect              | Day Trading              | Swing Trading                     |
|---------------------|--------------------------|-----------------------------------|
| Primary charts      | 5m / 15m                 | Daily (default) / Weekly          |
| Typical hold        | Minutes–hours            | 3–20+ trading days                |
| Risk per trade      | 0.25–1 %                 | 1–2 % (default 1 %)               |
| Stops               | Tight (ORB, VWAP, ATR)   | Structure / MA / swing low-high   |
| Targets             | 1–3 R same day           | 2–5 R over days/weeks             |
| Scanner focus       | RVOL, ORB, intraday VWAP | Trend, SMA alignment, 20-day highs, relative volume on daily |

## Indian symbol rule (same as day pack)

Plain name → try `SYMBOL.NS` first, then `SYMBOL.BO`.

- RELIANCE → RELIANCE.NS  
- NSDL → NSDL.NS (miss) → NSDL.BO  

Implemented in `scripts/yahoo_chart.py` and `scripts/scan.py`.

## Workflow

1. **Market Research**  
   - swing-scanner (`scan.py`) on daily or weekly → `trader/scans/`  
   - news-monitor + earnings-watch + congress-tracker for catalysts

2. **Trade Planning**  
   - swing-entry-exit for entry zone, structural stop, multi-R targets → `trader/plans/`  
   - optional swing-replay on historical daily bars → `trader/replays/`

3. **Trade Safety**  
   - swing-risk (position size with 1–2 % risk) → `trader/risk/`  
   - order-ticket (paper only, always asks confirmation) → `trader/tickets/` + journal

4. **Monitoring**  
   - price-alerts on key daily levels / moving averages

## Shared helpers

```bash
python3 scripts/trader_paths.py
python3 scripts/yahoo_chart.py RELIANCE 1d 6mo
python3 scripts/scan.py RELIANCE TCS INFY NSDL          # daily
python3 scripts/scan.py RELIANCE TCS --weekly           # weekly
```

All skills write timestamped + `*_latest.json` files under the shared `trader/` tree (same folders as the day-trading pack so both styles can coexist).

## Paper-only rule

Identical to the day pack: no broker connector, no real orders. Order-ticket always requires an explicit YES and records only a paper ticket + journal entry.

## References

- `references/swing-risk.md` – position sizing and swing-specific guidelines
- Data sources and Indian symbol handling reuse the day-trading helpers and notes

## When to use which pack

- Intraday / same-day ideas → day-trading pack  
- Multi-day / multi-week ideas → this swing-trading pack  
- Both packs share the same `trader/` folder and free-data constraints.
