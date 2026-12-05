#!/usr/bin/env python3
"""
Free Yahoo Finance chart data fetcher (no API key).
Uses the public chart endpoint. For personal/research use.
Handles US, NSE (.NS), BSE (.BO) symbols.

Indian symbol rule (per user):
  Try SYMBOL.NS first. If not found / empty / error, try SYMBOL.BO.
  Example: RELIANCE → RELIANCE.NS (found). NSDL → NSDL.NS (miss) → NSDL.BO (found).
"""
import json
import sys
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

USER_AGENT = "DayTradingSkill/1.0 (personal research; contact@example.com)"
BASE = "https://query1.finance.yahoo.com/v8/finance/chart"


def _raw_fetch(symbol: str, interval: str, range_: str) -> dict:
    url = f"{BASE}/{symbol}?interval={interval}&range={range_}"
    req = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode())


def is_valid_chart(data: dict) -> bool:
    """True if the response contains usable result + timestamps."""
    try:
        result = data.get("chart", {}).get("result")
        if not result:
            return False
        r = result[0]
        ts = r.get("timestamp") or []
        quote = (r.get("indicators") or {}).get("quote", [{}])[0]
        closes = quote.get("close") or []
        return bool(ts) and any(c is not None for c in closes)
    except Exception:
        return False


def resolve_symbol(symbol: str) -> tuple[str, dict]:
    """
    Resolve a user-supplied symbol.
    - If it already ends with .NS / .BO / . or looks like a US ticker, try as-is.
    - For plain Indian-looking names (or any plain symbol), try .NS then .BO.
    Returns (resolved_symbol, raw_data).
    """
    symbol = symbol.strip().upper()
    candidates = []

    if symbol.endswith((".NS", ".BO", ".NS.BO")) or "." in symbol:
        candidates = [symbol]
    else:
        # Prefer NSE, then BSE, then raw (US / other)
        candidates = [f"{symbol}.NS", f"{symbol}.BO", symbol]

    last_err = None
    for cand in candidates:
        try:
            data = _raw_fetch(cand, "1d", "5d")  # cheap probe
            if is_valid_chart(data):
                return cand, data
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as e:
            last_err = e
            continue

    # Fallback: return the first candidate even if weak, so caller can surface the error
    try:
        data = _raw_fetch(candidates[0], "1d", "5d")
        return candidates[0], data
    except Exception as e:
        raise RuntimeError(f"Could not resolve {symbol}. Last error: {last_err or e}") from e


def fetch_chart(symbol: str, interval: str = "5m", range_: str = "1d", resolve: bool = True) -> dict:
    if resolve and not (symbol.upper().endswith((".NS", ".BO")) or "." in symbol):
        resolved, _ = resolve_symbol(symbol)
        symbol = resolved
    return _raw_fetch(symbol, interval, range_)


def parse_ohlcv(data: dict) -> dict:
    result = data.get("chart", {}).get("result")
    if not result:
        return {"error": "no result", "raw_keys": list(data.keys())}
    r = result[0]
    ts = r.get("timestamp") or []
    quote = (r.get("indicators") or {}).get("quote", [{}])[0]
    opens = quote.get("open") or []
    highs = quote.get("high") or []
    lows = quote.get("low") or []
    closes = quote.get("close") or []
    volumes = quote.get("volume") or []
    meta = r.get("meta") or {}
    bars = []
    for i, t in enumerate(ts):
        if i >= len(closes) or closes[i] is None:
            continue
        bars.append({
            "ts": t,
            "datetime": datetime.fromtimestamp(t, tz=timezone.utc).isoformat(),
            "open": opens[i] if i < len(opens) else None,
            "high": highs[i] if i < len(highs) else None,
            "low": lows[i] if i < len(lows) else None,
            "close": closes[i],
            "volume": volumes[i] if i < len(volumes) else None,
        })
    return {
        "symbol": meta.get("symbol") or (result[0].get("meta") or {}).get("symbol"),
        "currency": meta.get("currency"),
        "exchange": meta.get("exchangeName"),
        "instrument": meta.get("instrumentType"),
        "regular_market_price": meta.get("regularMarketPrice"),
        "previous_close": meta.get("previousClose") or meta.get("chartPreviousClose"),
        "bars": bars,
        "meta": {
            "timezone": meta.get("timezone"),
            "gmtoffset": meta.get("gmtoffset"),
            "range": meta.get("range"),
            "interval": meta.get("dataGranularity"),
            "exchangeName": meta.get("exchangeName"),
        }
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: yahoo_chart.py SYMBOL [interval] [range]", file=sys.stderr)
        print("  interval: 1m 2m 5m 15m 30m 60m 1d 1wk 1mo (default 5m)", file=sys.stderr)
        print("  range: 1d 5d 1mo 3mo 6mo 1y 2y 5y max (default 1d)", file=sys.stderr)
        print("  Indian symbols: plain name tries .NS then .BO automatically.", file=sys.stderr)
        sys.exit(1)
    symbol = sys.argv[1]
    interval = sys.argv[2] if len(sys.argv) > 2 else "5m"
    range_ = sys.argv[3] if len(sys.argv) > 3 else "1d"
    try:
        # Always resolve plain names
        if not (symbol.upper().endswith((".NS", ".BO")) or "." in symbol):
            resolved, _ = resolve_symbol(symbol)
            symbol = resolved
            print(f"# resolved → {symbol}", file=sys.stderr)
        raw = _raw_fetch(symbol, interval, range_)
        parsed = parse_ohlcv(raw)
        print(json.dumps(parsed, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e), "symbol": symbol}), file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
