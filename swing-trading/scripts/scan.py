#!/usr/bin/env python3
"""Swing scanner: daily/weekly trend, MA alignment, breakout, relative strength using free Yahoo data."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from yahoo_chart import fetch_chart, parse_ohlcv, resolve_symbol
from trader_paths import ensure_subdirs, save_json, timestamp

def sma(values, period):
    if len(values) < period:
        return None
    return sum(values[-period:]) / period

def swing_scan(symbol: str, interval="1d", range_="6mo"):
    if not (symbol.upper().endswith((".NS", ".BO")) or "." in symbol):
        resolved, _ = resolve_symbol(symbol)
        symbol = resolved
    raw = fetch_chart(symbol, interval, range_, resolve=False)
    data = parse_ohlcv(raw)
    bars = data.get("bars") or []
    if len(bars) < 30:
        return {"symbol": symbol, "error": "insufficient bars", "bars_count": len(bars)}

    closes = [b["close"] for b in bars if b.get("close") is not None]
    highs  = [b["high"]  for b in bars if b.get("high")  is not None]
    lows   = [b["low"]   for b in bars if b.get("low")   is not None]
    vols   = [b["volume"] for b in bars if b.get("volume")]

    last = closes[-1]
    prev = closes[-2] if len(closes) > 1 else last
    pct = ((last - prev) / prev * 100) if prev else 0

    sma20 = sma(closes, 20)
    sma50 = sma(closes, 50)
    sma200 = sma(closes, 200) if len(closes) >= 200 else None

    # 20-day high/low for breakout context
    high20 = max(highs[-20:]) if len(highs) >= 20 else max(highs)
    low20  = min(lows[-20:])  if len(lows)  >= 20 else min(lows)

    # simple trend labels
    trend = "neutral"
    if sma20 and sma50:
        if last > sma20 > sma50:
            trend = "bullish"
        elif last < sma20 < sma50:
            trend = "bearish"

    above_200 = (last > sma200) if sma200 else None

    # volume dry-up or expansion (last 5 vs prior 20)
    rvol = None
    if len(vols) > 25:
        recent = sum(vols[-5:]) / 5
        base   = sum(vols[-25:-5]) / 20
        rvol = round(recent / base, 2) if base else None

    breakout = None
    if last >= high20 * 0.998:
        breakout = "near_20d_high"
    elif last <= low20 * 1.002:
        breakout = "near_20d_low"

    return {
        "symbol": data.get("symbol") or symbol,
        "exchange": data.get("exchange"),
        "last": last,
        "pct_change_1d": round(pct, 2),
        "sma20": round(sma20, 2) if sma20 else None,
        "sma50": round(sma50, 2) if sma50 else None,
        "sma200": round(sma200, 2) if sma200 else None,
        "trend": trend,
        "above_sma200": above_200,
        "high20": high20,
        "low20": low20,
        "breakout_flag": breakout,
        "rvol_5_20": rvol,
        "bars_count": len(bars),
        "currency": data.get("currency"),
        "interval": interval,
        "range": range_,
    }

def main():
    symbols = sys.argv[1:] or ["AAPL"]
    # allow optional --weekly
    weekly = False
    if "--weekly" in symbols:
        weekly = True
        symbols = [s for s in symbols if s != "--weekly"]
    interval = "1wk" if weekly else "1d"
    range_ = "2y" if weekly else "6mo"

    results = [swing_scan(s, interval, range_) for s in symbols]
    # simple ranking: prefer bullish + above 200 + near high
    def score(r):
        s = 0
        if r.get("trend") == "bullish": s += 2
        if r.get("above_sma200"): s += 1
        if r.get("breakout_flag") == "near_20d_high": s += 1
        if (r.get("rvol_5_20") or 0) > 1.3: s += 1
        return s
    ranked = sorted(results, key=score, reverse=True)

    out = {
        "mode": "paper",
        "style": "swing",
        "scanned_at": timestamp(),
        "interval": interval,
        "range": range_,
        "candidates": ranked[:10],
        "all_results": results,
        "source": "yahoo_chart",
    }
    path = save_json("scans", "swing_scan", out)
    print(json.dumps(out, indent=2))
    print(f"\n# wrote {path}", file=sys.stderr)

if __name__ == "__main__":
    main()
