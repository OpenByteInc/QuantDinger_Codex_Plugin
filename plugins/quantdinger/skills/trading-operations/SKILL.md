---
name: trading-operations
description: Monitor, explain, pause, stop, or emergency-stop QuantDinger trading when the user asks about active strategies, positions, trades, orders, PnL, or an operational incident.
---

# QuantDinger Trading Operations

Use this workflow for operational visibility and carefully controlled intervention.

## Read path

1. Check `check_health`, `whoami` and `get_capabilities`. Detailed cross-market snapshots require R and unrestricted market and instrument access. Respect narrower grants.
2. Match the question to the smallest relevant read.
   - For saved balances or holdings, use `runtime_overview(view="assets", scope="paper")` for simulation, `scope="live"` for live accounts. Keep the two separate. For one holding pass `symbol` and, when known, `market`. A filtered result omits portfolio totals. Check coverage and pagination before reporting a missing holding.
   - For consolidated live holdings use `list_portfolio_positions(overview=True)`. Without arguments this returns manual entries only.
   - For deployment health use `runtime_overview(view="runtime", strategy_id=...)`. For local orders use `view="orders"` with the relevant source and window. Local records alone cannot confirm broker status. For strategy details use `get_strategy`, `list_strategy_positions`, `list_strategy_trades` and `list_strategy_pending_orders` as needed.
3. Report scope, timestamp and coverage. Treat pending, stale, incomplete or unsupported snapshots as data limitations. Do not substitute legacy `runtime_overview()` counts, mix scopes or infer zero holdings. Separate observed facts from explanations.

## Intervention path

Before `stop_strategy` or `emergency_stop_trading`, display what will change and request an explicit confirmation. Use a new `idempotency_key` for each action and the tool's required confirmation flag.

A stop response with `status=stopping` means the worker has not acknowledged completion. Poll `get_strategy_command` using the returned command ID; report failures or a still-pending command accurately. Never create duplicate stop commands just to poll.

After an intervention, re-read `runtime_overview` and relevant order or position data. Report partial failures and any need for human follow-up; never claim that an exchange order was cancelled without confirmation from QuantDinger.

## Restrictions

- Do not reveal credentials or tokens.
- Do not place a new order while diagnosing or recovering from an incident unless the user begins a separate, explicitly confirmed launch or order request.
- Treat emergency stop as irreversible operational action, not a convenience command.
