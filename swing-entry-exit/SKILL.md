---
name: swing-entry-exit
description: Plan swing-trade entries, structural stops, and multi-R targets from daily/weekly charts and prior scan results. Use when the user wants a multi-day entry zone, swing stop, profit targets, or an R-multiple plan. Writes to trader/plans/.
---

# Swing Entry / Exit Planner

## Instructions

1. Load the latest swing scan or fetch fresh daily (or weekly) bars via the yahoo_chart helper.
2. Determine bias from trend, SMA alignment, and location vs 20-day range.
3. Propose:
   - Entry zone (pullback to rising 20-SMA, breakout retest, etc.)
   - Structural stop (below recent swing low / key MA / trend line)
   - At least two targets expressed as price and R-multiple (typically 2 R then 3–5 R)
   - Invalidation and a time-based review point (e.g. after 10 trading days)
4. Write the plan to trader/plans/swing_plan_<symbol>_latest.json.
5. Hand off to swing-risk for sizing.

Never produce a plan without a defined stop.
