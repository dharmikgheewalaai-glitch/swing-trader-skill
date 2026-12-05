---
name: swing-scanner
description: Scan for swing-trading setups on daily or weekly charts using free Yahoo Finance data. Looks for trend alignment (SMA 20/50/200), 20-day breakouts, relative volume, and relative strength. Use when the user asks to scan for swing candidates, multi-day setups, or weekly trend trades. Writes results to trader/scans/. Supports Indian symbols via .NS then .BO fallback.
---

# Swing Scanner

## Instructions

1. Ensure trader/scans/ exists (shared with the day pack).
2. Accept a list of symbols. Default interval = 1d, range = 6mo. Pass `--weekly` (or ask for weekly) to use 1wk / 2y.
3. Call the helper:
   ```bash
   python3 /home/workdir/.grok/skills/swing-trading/scripts/scan.py RELIANCE TCS INFY NSDL
   python3 /home/workdir/.grok/skills/swing-trading/scripts/scan.py RELIANCE --weekly
   ```
4. The scanner returns trend, SMA values, 20-day high/low proximity, simple RVOL, and a ranked candidate list.
5. Present a clean table (symbol, last, trend, above 200, breakout flag, RVOL) and point the user to the written JSON.
6. Offer next steps: news/earnings check, then swing-entry-exit planning.

Indian plain names are auto-resolved (.NS first, then .BO).
