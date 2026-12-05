---
name: swing-risk
description: Calculate position size and risk for swing trades (default 1 % risk, wider structural stops). Use when the user asks how many shares to buy for a multi-day hold or to check swing risk. Writes to trader/risk/.
---

# Swing Risk Manager

## Instructions

1. Require account equity and risk percent (default **1 %** for swing; allow 0.5–2 %).
2. Accept entry and stop from the user or from the latest plan in trader/plans/.
3. Apply the formulas in swing-trading/references/swing-risk.md.
4. Optionally enforce a max position-value percentage of equity.
5. Write result to trader/risk/ and clearly label style: "swing", mode: "paper".
6. Remind the user of total open risk if multiple swing positions are already journaled.

Refuse to size a trade that has no stop.
