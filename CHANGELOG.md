# Changelog

## 0.5.0 — Portfolio and runtime snapshots

- Both platform packages use the same verified MCP 0.9.0 wheel. Tool names and permissions are unchanged.
- Inspect live or paper holdings by symbol, consolidated live positions, deployment health and local orders. Detailed snapshots require a compatible gateway and unrestricted market and instrument read access.
- Direct first-time users to AI Research and the masked terminal prompt. Terminal setup now reports that the token was entered outside chat. Verify the snapshot arguments and older gateway responses in the connector tests.

## 0.4.0 — External-AI backtest research

- MCP 0.8.0: 80 gateway tools plus two local connection tools; matching backend required.
- Bounded explicit parameter batches, frozen backtest evidence and filtered saved-run comparisons.
- Ordinary backtest pricing per candidate; evidence/history/comparison reads do not invoke platform AI or charge credits.
- Updated strategy workflow, bilingual documentation and platform MCP packages.
- Refreshed plugin descriptions and starter prompts for factor research, parameter batches and saved-version comparisons; documented the independently published MCP 0.8.0 package and plugin/backend update requirements.

## 0.3.0 — Factor laboratory and strategy evolution

- MCP 0.7.0: 77 gateway tools plus two local connection tools, with matching backend required.
- Unified factor studies, owned custom factors, bounded parameter evolution and saved result pagination.
- Explicit AI usage consent, model pricing and usage statements; non-AI evolution remains unmetered.
- Correct asynchronous stop status and removal of the misleading paper-order cancellation alias.
- Updated workflow skills, Windows offline bundle and hash-locked Mac MCP wheel.
- Complete bilingual feature/tool documentation. Quick orders require R+T and stop before submission when identity verification fails or returns malformed data.

## 0.2.0 — Mac support and installation-first documentation

- Separate Mac installation entry with managed Python, hash-locked dependencies and native Keychain storage.
- Apple Silicon macOS CI, including cold startup, credential rotation and offline warm startup.
- Explicit Intel Mac rejection: the pinned cryptography dependency has no official Intel macOS wheel.
- English and Chinese quick starts, detailed installation guides, real plugin screenshot and original vector headers.
- Shorter plugin title and shared connector/skill synchronization across platform entries.
- Windows embedded runtime refreshed with the shared connector; upstream MCP remains 0.6.2.

## 0.1.0 — Initial GitHub distribution

- Separate QuantDinger Codex plugin marketplace and source repository.
- English and Simplified Chinese installation and usage guides.
- Windows x64 runtime with Python 3.13.15 and quantdinger-mcp 0.6.2.
- Credential connector, four workflow skills and isolated regression tests.
- macOS packaging is planned and is not included in this release.

The MCP service has an independent version history in the upstream repository.
