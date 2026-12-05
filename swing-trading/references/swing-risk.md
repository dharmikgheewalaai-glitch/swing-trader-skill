# Swing Trading Risk Guidelines

## Defaults

- Risk per trade: **1 %** of equity (range 0.5–2 % depending on conviction and volatility).
- Max open risk across all swing positions: 4–6 % of equity.
- Prefer structure-based stops (recent swing low/high, key MA, break of trend line) over pure ATR multiples, but ATR(14) or ATR(20) on daily can set a minimum distance.

## Position size

```
risk_dollars = account_equity * risk_pct
risk_per_share = abs(entry - stop)
shares = floor(risk_dollars / risk_per_share)
```

Clamp to whole shares (or exchange lot size when known). Also apply an optional max position-value cap (e.g. 15–25 % of equity) and take the more restrictive of the two.

## Targets & R-multiples

- First target often 2 R (scale out).
- Runner targets 3–5 R or measured-move / prior swing high/low.
- Time stop: re-evaluate after 8–15 trading days if the thesis is not playing out.

## Output shape (trader/risk/)

```json
{
  "mode": "paper",
  "style": "swing",
  "symbol": "RELIANCE.NS",
  "account_equity": 500000,
  "risk_pct": 0.01,
  "risk_dollars": 5000,
  "entry": 2850,
  "stop": 2720,
  "risk_per_share": 130,
  "shares": 38,
  "position_value": 108300,
  "targets": [
    {"price": 3110, "r_multiple": 2.0},
    {"price": 3370, "r_multiple": 4.0}
  ],
  "notes": "Daily close above 20/50 SMA, stop under recent swing low"
}
```
