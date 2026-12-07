---
name: strategy-lab
description: Create, compile, save, compare, evolve parameters, or backtest a QuantDinger Strategy API V2 strategy when the user asks to turn a market idea or strategy code into a testable trading strategy.
---

# QuantDinger Strategy Lab

Use this workflow to convert an idea into a reproducible strategy artifact, not a trading recommendation.

## Workflow

1. Call `check_health`, `whoami` and `get_capabilities` first.
2. Clarify the market, instruments, frequency, holding style, and risk constraints. Use `list_markets`, `search_symbols`, `get_klines`, templates, universes, or factors only when needed.
3. Call `get_strategy_authoring_contract` and `list_strategy_templates` before generating Strategy API V2 code.
4. Compile code with `compile_strategy_code`. Fix failures before saving or backtesting.
5. Save a compiled source with `save_strategy_source`, using a new `idempotency_key`.
6. Submit a backtest with `submit_backtest`, preferring an owned `source_id` and optional `version_id`; use the returned job ID and `wait_for_job` or bounded streaming to retrieve its result.
7. Read `get_backtest_evidence` for the saved source hash, parameters, data coverage and costs; set `include_source=true` when analyzing the executed code. A missing legacy source snapshot is unavailable evidence, not permission to substitute current editor code.
8. Report the code/source version, date range, data provenance, assumptions, return, drawdown, trade count, costs, and known limitations. Distinguish observed data from interpretation.

## Parameters proposed by the user's own AI

1. Use `submit_backtest_batch` when you already have explicit parameter groups, without invoking platform AI. Supply one owned source/version or code and shared dates, capital, commission and slippage.
2. Submit 1–20 distinct `candidates`; each object overrides common `params`. Put original parameters first if an original-strategy baseline is wanted. The first submitted candidate is the baseline; no extra baseline run is charged. Honor the user's budget and split larger authorized studies into bounded batches.
3. Ordinary backtest pricing applies once per candidate. Reuse the same idempotency key for an identical retry. Failed/cancelled batches refund unfinished candidates; completed candidates retain their charge and saved history. Read the job receipt for settlement.
4. Wait for the existing job, then read `get_job_result(section="ranking")`. Candidates share batch-local input caches and save separate `runId` records. Read evidence and curve/trade sections for relevant candidates rather than requesting every large result at once.
5. Filter `list_backtest_runs` by source/strategy, symbol, market, timeframe, overlapping backtest dates or creation dates. Use `compare_backtest_runs` for 2–20 saved runs with an explicit baseline when needed. Report differences in costs, intervals or data identity; unknown data identity is not proof of comparability.

This workflow does not invoke a platform model, change source parameters or start trading. Saved-evidence and comparison reads do not charge credits.

## Parameter evolution

1. Read `get_evolution_parameter_space` for the selected source. Only optimize declared parameters; keep unselected parameters fixed.
2. Agree the date range, objective and candidate budget from the user's request. Use full-period comparison by default; segmented validation is an optional advanced mode. Do not expand a small budget into exhaustive search.
3. Call `estimate_evolution` with the selected parameters and configuration. Reuse its `sourceHash` as `source_hash` when submitting. If the source changed, re-estimate instead of silently optimizing different code.
4. AI guidance uses actual model credits. Read `list_ai_models` and the capability billing rules; set `allow_ai_billing=true` only when the user authorized that paid research. Random, grid and TPE evolution do not call AI. Do not automatically replace one method with a paid method.
5. Submit once with `submit_evolution`. Poll the job, then read the result summary and requested sections using `get_job_result`. Present candidate returns, costs and objective rankings without selecting a live deployment for the user.
6. Use `list_backtest_runs`, `get_backtest_run` and `list_ai_usage` when reopening results or explaining charges. Saving selected parameters and starting a strategy are separate actions; parameter research never starts trading.

## Handoff to live trading

A passing compilation or a favorable backtest is not authority to trade. When the user asks to deploy, hand off to `live-launcher`, which must obtain a separate explicit confirmation.

## Restrictions

- The strategy manifest owns market, instrument, frequency, warmup, dependencies, and leverage. Do not invent alternate backtest overrides.
- Every mutating call requires a unique `idempotency_key`.
- Do not save exchange credentials, access tokens, or personally sensitive data in strategy source or parameters.
