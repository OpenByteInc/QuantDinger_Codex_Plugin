<p align="center"><a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="https://ai.quantdinger.com">打开 QuantDinger ↗</a></p>

![QuantDinger：把交易想法变成可以验证的策略](docs/assets/hero-zh.svg)

<p align="center">
  <a href="https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/actions/workflows/validate.yml"><img src="https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/actions/workflows/validate.yml/badge.svg" alt="构建与测试" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-b5f36e?style=flat-square" alt="Apache 2.0" /></a>
  <img src="https://img.shields.io/badge/plugin-0.5.0-253c4c?style=flat-square" alt="插件 0.5.0" />
  <img src="https://img.shields.io/badge/Windows_+_macOS-available-253c4c?style=flat-square" alt="Windows 与 macOS" />
</p>

**说出交易想法，写成策略，再让历史数据检验。**

研究**美股、港股、ETF 和加密货币**，编写策略、保存回测、查看账户——连接自己的 QuantDinger，在一个 Codex 对话中完成。

**[安装插件](#1-安装插件)** · **[连接账户](#2-连接自己的账户)** · **[第一次回测](#3-完成第一次回测)** · **[详细教程](docs/INSTALL.zh-CN.md)**

## 1. 安装插件

准备支持插件的 Codex 客户端、Git，以及可以运行 `codex --version` 的终端。如果找不到命令，请先安装 [Codex CLI](https://developers.openai.com/codex/cli)。按电脑系统**选择一种**安装：

### Windows · 打开 PowerShell

```powershell
codex plugin marketplace add OpenByteInc/QuantDinger_Codex_Plugin
codex plugin add quantdinger@quantdinger
```

支持 Windows 10/11 x64，已内置 Python 和依赖，首次启动在本机校验并解压。**不用自己安装 Python。**

### Mac · 打开“终端”

先用 [uv 官方安装器](https://docs.astral.sh/uv/getting-started/installation/)安装 `uv`，已有则跳过：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

然后安装 Mac 插件：

```bash
codex plugin marketplace add OpenByteInc/QuantDinger_Codex_Plugin
codex plugin add quantdinger-macos@quantdinger
```

支持 **Apple Silicon（M 系列）Mac**，本版暂不支持 Intel Mac。首次启动会下载独立 Python 3.13 和经过哈希锁定的依赖，**请保持联网并等待初始化完成**。后续启动复用环境。

> **装好了？** 新建一个 **Codex 任务**，输入 `@`，选择 **QuantDinger**（Windows）或 **QuantDinger for Mac**。也可以打开详情，点击 **“立即试用 / Try now”**。

![Codex 中的真实 QuantDinger 插件界面，右上角为 Try now，下方为示例入口](docs/assets/codex-plugin-screen.png)

<sub>维护者提供的真实 Windows 截图。点击右上角 Try now，或选择一个示例开始。截图拍摄于 0.2.0 缩短标题、增加 Mac 入口之前；不同 Codex 版本的布局和文字可能略有不同。</sub>

## 2. 连接自己的账户

1. 登录 [QuantDinger](https://ai.quantdinger.com)。
2. 在 [AI 投研 → 我的 Agent / MCP / CLI](https://ai.quantdinger.com/#/ai-asset-analysis?connectAI=1) 签发令牌。首次检查只需读取权限（R）。自建用户请在自己的实例中操作。
3. 使用[终端隐藏输入](docs/INSTALL.zh-CN.md#不想把-token-发到聊天里)运行 `configure`，在提示出现后粘贴令牌。成功时会显示 `connected`。
4. 回到 Codex，发送「检查我的 QuantDinger 连接，核实服务地址、权限和是否仅限模拟交易。不要下单。」

连接不会启动交易。令牌保存在系统凭据库中。在聊天里粘贴令牌会留下记录。保存策略和运行回测还需要工作区写入（W）和回测（B）权限。

## 3. 完成第一次回测

复制下面这段到同一个任务：

```text
为 NVDA 编写 MA20/MA60 均线交叉策略，回测最近 90 天。
初始资金 10,000，手续费 0.1%，滑点 0.05%。
保存结果，返回 runId、实际数据日期、收益率、最大回撤、
完整交易数量和未平仓仓位。
不要部署策略，也不要开始交易。
```

Codex 会检查并保存策略、提交回测、等待完成，再解释结果。返回的 **`runId`** 对应 QuantDinger 的标准回测记录。解读时一起检查实际日期、成本、完整交易和剩余持仓；某些行情区间没有完整平仓交易，也可能是正常结果。

| 下一步想探索什么 | 可以直接这样问 |
| --- | --- |
| **港股 · 腾讯** | 分析 0700.HK 最近 90 天的趋势、成交量和历史回撤，注明数据日期。 |
| **ETF · SPY** | 在相同日期、资金、手续费和滑点设置下，对比均线策略与 RSI 策略。 |
| **加密货币 · BTC/USDT** | 回测带趋势过滤、RSI 入场、2% 止损、3% 止盈和最长持仓时间的策略，检查完整交易。 |
| **账户 · 只读查看** | 查看我的模拟账户持仓、策略成交和挂单，解释异常，不修改任何状态。 |

## 从市场研究到交易运行

当前源码为插件 **0.5.0**，包含 **MCP 0.9.0**：80 个后端工具，加上本地的 `connect_quantdinger` 和 `connection_status`。从市场安装取得的是该市场已发布版本；尚未发布的源码改动可通过[本地安装流程](docs/INSTALL.zh-CN.md)使用。新增研究工具还需要对应后端更新。

[MCP 0.9.0 已发布到 PyPI](https://pypi.org/project/quantdinger-mcp/0.9.0/)。插件使用自己的锁定运行包，单独执行 pip 升级不会更新插件；需要另行更新插件，再新建 Codex 任务。

| 功能 | 可以完成什么 |
| --- | --- |
| 市场研究 | 资产搜索、交易规格、报价、K 线、已存储股票基本面与时点标的池查询 |
| 因子实验室 | 单因子研究、多因子比较、加权组合；自定义因子校验、保存与归档 |
| 策略开发 | 获取 Strategy API V2 契约/模板、编译代码、保存源码、查看和恢复版本 |
| 策略回测 | 使用代码或保存的源码版本回测；提交 1–20 组参数、统一日期和费用并返回排名；读取冻结源码与行情依据、筛选历史、比较不同版本 |
| 策略进化 | 发现参数、估算候选预算、AI/TPE/随机/网格搜索；默认完整区间，可选分段验证 |
| 图表指标与通知 | 校验/保存图表指标，管理指标信号通知任务 |
| 账户与运行 | 查看账户、持仓、成交、挂单和运行状态；准备停止状态的部署，查询停止执行回执 |
| 权限与费用 | 查看令牌能力、模型价格与实际用量；下单、停止、紧急停止需对应权限与明确确认 |

五个工作流技能分别负责连接设置、策略实验、因子研究、部署准备和交易运行。例如：

```text
使用我保存的策略和我提供的三组参数。
统一回测最近一年，手续费和滑点均为 0.05%。
按收益排名，对比回撤和交易次数，并返回每次回测保存的依据。
```

批量参数由用户自己的 AI 提供，不调用平台模型；每个候选按普通回测价格扣积分，依据、历史和对比读取不扣积分。第一组参数作为对照，不额外增加基准回测。没有冻结源码的旧记录会明确返回不可用。

```text
在我选择的标的池上比较最近一年的动量和波动率因子。
使用相同日期与费用，同时研究加权组合，并保存研究结果。
```

```text
读取我已保存策略的可调参数，估算 24 个候选的 TPE 搜索。
使用完整所选区间，展示对比，不修改已保存策略。
```

完整工具与 Scope 见 [MCP 功能清单](https://github.com/OpenByteInc/QuantDinger/blob/main/mcp_server/README_CN.md)。因子研究产生研究记录，不生成可执行策略。新建部署默认停止。启动时可使用网页或具备相应权限的 [QuantDinger CLI](https://github.com/OpenByteInc/QuantDinger/blob/main/cli/README_CN.md)。MCP 插件没有启动工具。基本面工具读取已有快照，不执行同步；当前没有独立 AI 投研报告生成工具。

```text
查找这个策略和标的最近一个月的回测记录。
直接对比已保存版本的收益、回撤和交易次数，不重新回测。
列出各次回测保存的源码、数据覆盖和费用差异，
标出缺失的依据，以及影响可比性的设置差异。
```

```text
你的 Codex → 本地 QuantDinger 插件 → 你的 QuantDinger 后端
```

**[完整安装、自托管、更新与排错教程 →](docs/INSTALL.zh-CN.md)** · **[反馈问题 →](https://github.com/OpenByteInc/QuantDinger_Codex_Plugin/issues)**

<details>
<summary>费用、数据与权限说明</summary>

- 因子研究和非 AI 进化不收研究/进化积分。AI 引导需要明确计费授权，按实际模型用量扣费；普通回测使用独立配置价格，可查询后端能力获取当前计费规则。Codex 使用费用另行计算。
- 助手利用工具完成研究，当前版本没有单独暴露原生 AI 投研报告生成工具。
- 为减少时区和数据源末日数据未就绪造成的失败，历史数据可能有意排除最近一天，请以实际返回日期为准。
- 实际市场和操作能力由后端与账户权限决定，连接账户不代表授权交易。
- 卸载插件不会停止后端策略或撤销 Token。
- 本仓库是独立 GitHub 市场源，不代表已上架 OpenAI 官方公共目录或获得其背书。历史回测不保证未来收益。详见[安全与数据处理](SECURITY.md)。

</details>

---

[构建与测试](BUILDING.md) · [参与贡献](CONTRIBUTING.md) · [更新记录](CHANGELOG.md) · [Apache-2.0](LICENSE) · [第三方声明](NOTICE) · [后端与 MCP 源码](https://github.com/OpenByteInc/QuantDinger)
