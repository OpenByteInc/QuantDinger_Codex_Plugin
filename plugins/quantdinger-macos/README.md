# QuantDinger for Mac

Research US stocks, Hong Kong stocks, ETFs and crypto from Codex. Build strategies, save backtests and inspect your QuantDinger accounts.

This is the macOS entry, version 0.5.0, with quantdinger-mcp 0.9.0 and five workflow skills. It supports Apple Silicon (M-series) Macs. Intel Macs are not supported in this release.

The package exposes 80 backend tools and two local connection tools. Supported workflows include market/stored-fundamental queries, single/multi-factor and weighted-combination research, custom factors, Strategy API V2 sources and backtests, AI/TPE/random/grid evolution, saved result pagination, indicators/alerts and account/runtime observations. See the [full tool and permission inventory](https://github.com/OpenByteInc/QuantDinger/blob/main/mcp_server/README.md).

Factor research and non-AI evolution have no research/evolution credit charge. AI evolution needs explicit billing consent and uses actual model usage; ordinary backtests have a separate configurable price. Query backend capabilities before starting. New tools require the matching backend update. New deployments are stopped. To start one, use the web app or the [QuantDinger CLI](https://github.com/OpenByteInc/QuantDinger/blob/main/cli/README.md) with the required permissions. The MCP plugin has no start tool. Factor research does not generate strategies.

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) once, then:

```bash
codex plugin marketplace add OpenByteInc/QuantDinger_Codex_Plugin
codex plugin add quantdinger-macos@quantdinger
```

First launch downloads managed Python 3.13 and hash-locked dependencies into `~/Library/Application Support/QuantDinger/Connector/runtimes`. Later launches reuse the isolated environment. Tokens use macOS Keychain. To avoid entering a token in chat, run `/bin/bash scripts/launch-quantdinger.sh configure` from this folder for a masked prompt.

- [English installation guide](https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/blob/main/docs/INSTALL.md)
- [简体中文安装指南](https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/blob/main/docs/INSTALL.zh-CN.md)
- [Build and tests](https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/blob/main/BUILDING.md)
- [Security](https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/blob/main/SECURITY.md)

Default backend: `https://ai.quantdinger.com`. Use your own scoped Agent Token. Connecting does not authorize trading; hosted operations may consume credits. Uninstalling does not revoke tokens or stop backend strategies. This is GitHub distribution, separate from OpenAI's public directory. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
