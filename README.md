<p align="center"><a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="https://ai.quantdinger.com">Open QuantDinger ↗</a></p>

![QuantDinger — your trading research desk inside Codex](docs/assets/hero-en.svg)

<p align="center">
  <a href="https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/actions/workflows/validate.yml"><img src="https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/actions/workflows/validate.yml/badge.svg" alt="Build and tests" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-b5f36e?style=flat-square" alt="Apache 2.0" /></a>
  <img src="https://img.shields.io/badge/plugin-0.4.0-253c4c?style=flat-square" alt="Plugin 0.4.0" />
  <img src="https://img.shields.io/badge/Windows_+_macOS-available-253c4c?style=flat-square" alt="Windows and macOS" />
</p>

**Describe your trading idea. Build the rules. See what the historical data says.**

Research **US stocks, Hong Kong stocks, ETFs and crypto**, build strategies, save backtests and inspect your accounts — all from a Codex conversation connected to your own QuantDinger account.

**[Install](#1-install)** · **[Connect](#2-connect-your-account)** · **[First backtest](#3-run-your-first-backtest)** · **[Detailed guide](docs/INSTALL.md)**

## 1. Install

You need a plugin-capable Codex client, Git, and a terminal where `codex --version` works. If the command is missing, install the [Codex CLI](https://developers.openai.com/codex/cli). Choose **one** platform:

### Windows · PowerShell

```powershell
codex plugin marketplace add OpenByteInc/QuantDinger_Codex_Plugin
codex plugin add quantdinger@quantdinger
```

Windows 10/11 x64. Python and dependencies are bundled and extracted locally. **No Python installation needed.**

### Mac · Terminal

Install `uv` once with its [official installer](https://docs.astral.sh/uv/getting-started/installation/) (skip if installed):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then install the Mac plugin:

```bash
codex plugin marketplace add OpenByteInc/QuantDinger_Codex_Plugin
codex plugin add quantdinger-macos@quantdinger
```

Supports **Apple Silicon Macs (M series)**. Intel Macs are not supported in this release. First launch downloads managed Python 3.13 and hash-locked dependencies into an isolated user environment. **Stay online and allow the initial setup to finish.** Later launches reuse the environment.

> **Installed?** Open a **new Codex task**, type `@`, and select **QuantDinger** (Windows) or **QuantDinger for Mac**. You can also open its details and click **Try now**.

![Real QuantDinger plugin screen with Try now and example prompts](docs/assets/codex-plugin-screen.png)

<sub>Real Windows capture supplied by the maintainer. Click Try now at the top right, or choose a prompt. This capture predates the shorter title and Mac entry in 0.2.0; your client's labels may differ.</sub>

## 2. Connect your account

1. Sign in to [QuantDinger](https://ai.quantdinger.com).
2. Open **[Profile → Agent Tokens](https://ai.quantdinger.com/#/profile?tab=agentTokens)** and issue a scoped token. Start with paper-only permissions.
3. In your plugin-enabled task, send: **“Connect my QuantDinger account and verify my permissions. Do not place any orders.”**
4. Supply the token when prompted. Check the returned **endpoint, permissions and paper-only status**.

**Success looks like:** `connected`, with a verified account and permissions. Continue in the same conversation. Connecting does not start trading.

On Mac, a Keychain prompt may appear. Confirm it belongs to the QuantDinger runtime you just installed. The token's local copy lives in the OS vault; tokens entered in chat also remain in chat/tool history. Prefer a [masked terminal prompt](docs/INSTALL.md#keep-your-token-out-of-chat) if you want to avoid that.

## 3. Run your first backtest

Copy this into the same task:

```text
Build an NVDA MA20/MA60 crossover strategy and backtest the last 90 days.
Use 10,000 initial capital, 0.1% fees and 0.05% slippage.
Save the result. Return its runId, actual data dates, return,
maximum drawdown, completed trades and any remaining position.
Do not deploy or start trading.
```

Codex checks and saves the strategy, submits the backtest, waits for completion, and explains the results. The **`runId`** identifies the standard saved record in QuantDinger. Check the actual date range, costs, closed trades and open positions together; some periods legitimately produce no closed trades.

| Explore next | Try asking |
| --- | --- |
| **Hong Kong · Tencent** | Analyze 0700.HK over 90 days: trend, volume and historical drawdown. Show the data dates. |
| **ETF · SPY** | Compare moving-average and RSI strategies with identical dates, capital, fees and slippage. |
| **Crypto · BTC/USDT** | Backtest RSI entries with a trend filter, 2% stop, 3% take profit and a maximum holding period. Inspect completed trades. |
| **Portfolio · Read only** | Show my paper-account positions, strategy fills and pending orders. Explain issues without changing anything. |

## One workflow, from research to operations

This checkout is plugin **0.4.0**, bundling **MCP 0.8.0**: 80 backend tools plus `connect_quantdinger` and `connection_status` locally. A marketplace installation uses the version published to that marketplace; unpublished checkout changes are available through the [local installation workflow](docs/INSTALL.md#update-local-install-and-uninstall). New research tools require the corresponding backend update.

[MCP 0.8.0 is published on PyPI](https://pypi.org/project/quantdinger-mcp/0.8.0/). The plugin bundles its own pinned runtime: upgrading a standalone pip installation does not update the plugin. Update the plugin separately, then open a new Codex task.

| Capability | What you can do |
| --- | --- |
| Market research | Search assets, inspect venue specifications, quotes, OHLCV, stored equity fundamentals and point-in-time universes |
| Factor laboratory | Research one factor, compare multiple factors, add a weighted combination; validate, save and archive custom factors |
| Strategy authoring | Read the Strategy API V2 contract/templates, compile code, save sources and inspect/restore versions |
| Backtesting | Run code or a saved source version; submit 1–20 explicit parameter groups with shared dates/costs and ranked results; read frozen source/data evidence, filtered history and saved-version comparisons |
| Strategy evolution | Discover parameters, estimate a candidate budget, search with AI/TPE/random/grid; full-period comparison by default, segmented validation optional |
| Chart indicators and alerts | Validate/save chart indicators and manage indicator signal-notification tasks |
| Accounts and operations | Read accounts, positions, fills, pending orders and runtime state; prepare stopped deployments and inspect stop acknowledgements |
| Permissions and costs | Inspect token capabilities, model prices and actual usage; order/stop/emergency actions require their respective permissions and confirmations |

The five workflow skills are connection setup, strategy lab, factor lab, deployment preparation and trading operations. For example:

```text
Use my saved strategy and the three parameter groups I provide.
Backtest them over the same year with 0.05% commission and 0.05% slippage.
Rank by return, compare drawdown and trades, and return each run's frozen evidence.
```

Explicit parameter batches use your own AI's proposals and do not call a platform model. Each candidate is charged at the ordinary backtest rate; evidence/history/comparison reads are free. The first submitted candidate is the baseline, with no extra baseline run. Existing records without frozen source report it as unavailable.

```text
Compare momentum and volatility factors on my selected universe over the past year.
Use the same dates and fees, include a weighted combination, and save the research.
```

```text
Inspect my saved strategy's tunable parameters and estimate a TPE search of 24 candidates.
Use the full selected period. Show the comparison without changing the saved strategy.
```

See the [complete MCP tool/scope inventory](https://github.com/OpenByteInc/QuantDinger/blob/main/mcp_server/README.md). Factor research produces research records, not executable strategies. Strategy creation leaves a deployment stopped; startup is performed in the web UI. Stored fundamentals are queried, not synchronized. No standalone AI report-generation tool is exposed.

```text
Find my backtests for this strategy and instrument from the last month.
Compare the saved versions' returns, drawdowns and trade counts without rerunning.
Show the frozen source, data coverage and cost differences for each run.
Flag missing evidence and differences that affect comparability.
```

```text
Your Codex → Local QuantDinger plugin → Your QuantDinger backend
```

**[Installation, self-hosting, updates & troubleshooting →](docs/INSTALL.md)** · **[Report an issue →](https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/issues)**

<details>
<summary>Costs, data and permissions</summary>

- Factor research and non-AI evolution do not charge research/evolution credits. AI-guided evolution requires explicit billing consent and charges actual model usage. Ordinary backtests use a separate configurable price; query backend capabilities for current rates. Codex usage is separate.
- The assistant assembles research from tools. No separate native AI report-generation tool is exposed in this release.
- Historical data may intentionally exclude the latest day for timezone/provider availability reasons. Compare actual returned dates.
- Supported markets and actions depend on the backend and account permissions. Connecting does not authorize trading.
- Uninstalling does not stop server-side strategies or revoke tokens.
- GitHub distribution is separate from OpenAI's public directory and is not an endorsement. Historical results do not guarantee future performance. See [security and data handling](SECURITY.md).

</details>

---

[Build & test](BUILDING.md) · [Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Apache-2.0](LICENSE) · [Third-party notices](NOTICE) · [Backend & MCP source](https://github.com/OpenByteInc/QuantDinger)
