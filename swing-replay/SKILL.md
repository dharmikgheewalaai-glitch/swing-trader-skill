---
name: swing-replay
description: Replay past daily or weekly price action for swing practice using free Yahoo historical data. Use when the user wants to walk through a prior swing setup bar-by-bar or week-by-week. Saves sessions to trader/replays/.
---

# Swing Replay

## Instructions

1. Accept symbol + approximate start date (or a look-back range) and interval (1d default, 1wk optional).
2. Fetch historical bars with the yahoo_chart helper (range 1y–2y is usually enough).
3. Present bars in chronological order (or in weekly batches). At each step show close, location vs SMAs, and the user’s hypothetical position.
4. Let the user declare entry, stop, and targets as the bars arrive; record the decisions.
5. At the end compute hypothetical R-multiple and P&L, then save the session under trader/replays/.
6. Focus the debrief on process (did they wait for the close, honor the stop, scale correctly) rather than any single outcome.
