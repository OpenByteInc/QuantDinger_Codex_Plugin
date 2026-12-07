---
name: factor-lab
description: Research single or multiple QuantDinger factors, compare weighted combinations, manage custom expressions, or reopen factor research results without generating a trading strategy.
---

# QuantDinger Factor Laboratory

1. Call `whoami` and `get_capabilities`. Discover visible universes with `list_universes` and factors with `list_factors`; do not invent factor IDs or use another tenant's private factors.
2. Resolve the universe, date range, frequency, holding period and costs. One selected factor runs single-factor research. Multiple factors compare each factor on the same research inputs; `combine=true` additionally evaluates their specified weights and directions.
3. For custom expressions, call `validate_factor_expression` before `save_custom_factor`. Saving requires W scope and an idempotency key. Archiving requires explicit user intent and `confirm_archive=true`.
4. Call `submit_factor_study` with B scope and a new idempotency key. Default to full-period research; use segmented evaluation only when requested for a multi-factor study. Do not generate strategies or add stop-loss/position-management rules as a side effect.
5. Poll the returned job. Read `get_job_result` summary first, then paginate the needed sections. Reopen persisted research with `list_factor_runs` and `get_factor_run`; preserve the original inputs and provenance when comparing results.
6. Explain IC, group returns, turnover, costs and coverage using the returned evidence. Distinguish a factor correlation study or weighted research portfolio from a deployed trading strategy. Use neutral descriptions and do not make a trading decision for the user.

Factor research does not invoke AI or consume AI credits under the current capability contract. Check server capabilities instead of assuming every connected deployment has identical billing or features. If a required route is unavailable, report a backend-version mismatch instead of silently switching to a different workflow.
