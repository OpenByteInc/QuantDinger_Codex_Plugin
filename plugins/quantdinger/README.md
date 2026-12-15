# QuantDinger plugin

Research US stocks, Hong Kong stocks, ETFs and crypto; build strategies, run backtests and inspect trading activity from Codex.

This folder is the installable Windows x64 plugin, version 0.5.0. It includes quantdinger-mcp 0.9.0, Python 3.13.15, a credential connector and five workflow skills. Mac users should install `quantdinger-macos@quantdinger` from the same marketplace.

The package exposes 80 backend tools and two local connection tools. Supported workflows include market/stored-fundamental queries, single/multi-factor and weighted-combination research, custom factors, Strategy API V2 sources and backtests, AI/TPE/random/grid evolution, saved result pagination, indicators/alerts and account/runtime observations. See the [full tool and permission inventory](https://github.com/OpenByteInc/QuantDinger/blob/main/mcp_server/README.md).

Factor research and non-AI evolution have no research/evolution credit charge. AI evolution needs explicit billing consent and uses actual model usage; ordinary backtests have a separate configurable price. Query backend capabilities before starting. New tools require the matching backend update. New deployments are stopped. To start one, use the web app or the [QuantDinger CLI](https://github.com/OpenByteInc/QuantDinger/blob/main/cli/README.md) with the required permissions. The MCP plugin has no start tool. Factor research does not generate strategies.

- [English installation and usage guide](https://github.com/OpenByteInc/QuantDinger_Codex_Plugin#readme)
- [简体中文安装与使用说明](https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/blob/main/README.zh-CN.md)
- [Build the runtime](BUILDING.md)
- [Security and credential handling](https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/blob/main/SECURITY.md)

Default backend: `https://ai.quantdinger.com`. Supply your own scoped Agent Token through the connection tool, or run `scripts/launch-quantdinger.cmd configure` for a masked terminal prompt. Tokens supplied in chat are present in conversation/tool history; the connector stores its local copy in the OS credential vault.

The first launch verifies and extracts the bundled runtime. No system Python or pip is required. Cloud operations need network access and may consume QuantDinger credits. Connecting or installing does not authorize a trade. Uninstalling does not stop strategies already running on the backend.

This is a GitHub-distributed plugin, not an OpenAI public-directory listing. Historical results do not guarantee future performance. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
