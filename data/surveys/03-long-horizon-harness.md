# 长程Harness：近三个月研究分类

时间范围：2026-07-17 至 2026-10-17。资料截至 2026-10-16。收录 27 篇。

研究长任务和跨会话执行中的状态保持、上下文管理、任务编排、验证恢复与资源调度，覆盖软件开发、科研和具身任务。

按主要研究贡献归档，交叉方向单独标注；日期为 arXiv 首发日期。

## 状态与执行编排

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-07-24 | [StateAct](https://arxiv.org/abs/2607.22798) | 以程序状态为主要操作对象，GUI 子 Agent 处理必要交互，独立结束门检查产物并用新上下文分解任务。 | - | [HF](https://huggingface.co/papers/2607.22798) · [PDF](https://arxiv.org/pdf/2607.22798) |
| 2026-08-03 | [LongHorizon-Harness](https://arxiv.org/abs/2608.01964) | 管理、执行、审计分离；外部任务状态只吸收独立验证的环境事实，每轮执行器采用新上下文。 | - | [HF](https://huggingface.co/papers/2608.01964) · [PDF](https://arxiv.org/pdf/2608.01964) |
| 2026-08-04 | [OneDayAgent](https://arxiv.org/abs/2608.05013) | 把跨环境请求分解为有界子任务，管理执行记忆，并验证和修复最终交付物。 | - | [HF](https://huggingface.co/papers/2608.05013) · [PDF](https://arxiv.org/pdf/2608.05013) |
| 2026-08-15 | [StateM](https://arxiv.org/abs/2608.15089) | 围绕持久状态、阶段局部上下文、已检查的状态转移和可恢复 runbook 组织执行。 | Harness自进化 | [HF](https://huggingface.co/papers/2608.15089) · [PDF](https://arxiv.org/pdf/2608.15089) |
| 2026-08-24 | [Prime Agent](https://arxiv.org/abs/2608.23552) | 持久 REPL、跨轨迹历史与技能、递归子 Agent 及恢复和资源核算共同支持长程执行。 | Harness自进化 | [HF](https://huggingface.co/papers/2608.23552) · [PDF](https://arxiv.org/pdf/2608.23552) |
| 2026-08-27 | [PILOT](https://arxiv.org/abs/2608.26530) | 监督者可在执行过程中重定向或终止 worker，并把经验整理成后续可用的技能和记忆。 | Harness自进化 | [HF](https://huggingface.co/papers/2608.26530) · [PDF](https://arxiv.org/pdf/2608.26530) |
| 2026-09-27 | [Raven](https://arxiv.org/abs/2609.33439) | Host Agent 跨领域分解任务、匹配模型与 Harness、协调依赖，并持久保存经验以构造和演化专用 Harness。 | Harness自进化 | [HF](https://huggingface.co/papers/2609.33439) · [PDF](https://arxiv.org/pdf/2609.33439) |

## 长程软件与科研

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-09-01 | [Harness-of-Harness](https://arxiv.org/abs/2609.01481) | 在已有编码 Harness 之上循环规划、编码与独立测试，用可验证增量和版本历史支持多日开发。 | - | [HF](https://huggingface.co/papers/2609.01481) · [PDF](https://arxiv.org/pdf/2609.01481) |
| 2026-10-06 | [Stateless Language Agents](https://arxiv.org/abs/2610.07625) | 由 Harness 持有候选解和测量结果，每次给无状态 Agent 重建角色上下文，协调研究方向与实验分配。 | - | [HF](https://huggingface.co/papers/2610.07625) · [PDF](https://arxiv.org/pdf/2610.07625) |
| 2026-10-06 | [HERMES / Dev-Primitives](https://arxiv.org/abs/2610.07832) | 把仓库组件封装为可执行开发原语，按依赖动态激活，并把错误证据映射回需修改的组件。 | - | [HF](https://huggingface.co/papers/2610.07832) · [PDF](https://arxiv.org/pdf/2610.07832) |
| 2026-10-08 | [Incremental-OEDR / Structured Harness](https://arxiv.org/abs/2610.11566) | 将研究报告拆成大纲、章节和持久证据池，跨多次更新保留有效内容、修订过时信息。 | - | [HF](https://huggingface.co/papers/2610.11566) · [PDF](https://arxiv.org/pdf/2610.11566) |

## 上下文与记忆

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-07-23 | [Agentic Context Management](https://arxiv.org/abs/2607.21503) | 把记忆视为从摄取、范围管理到预判、压缩和整合的生命周期，重点分析长对话的成本与保真。 | - | [HF](https://huggingface.co/papers/2607.21503) · [PDF](https://arxiv.org/pdf/2607.21503) |
| 2026-07-30 | [MemHarness](https://arxiv.org/abs/2607.28272) | 根据当前任务状态批评并重建检索到的旧经验，减少直接重放旧记忆造成的负迁移。 | - | [HF](https://huggingface.co/papers/2607.28272) · [PDF](https://arxiv.org/pdf/2607.28272) |
| 2026-08-28 | [ContextPilot](https://arxiv.org/abs/2608.28476) | 提供规划、长期记忆与上下文卸载工具，并以细粒度强化学习训练关键上下文编辑决策。 | - | [HF](https://huggingface.co/papers/2608.28476) · [PDF](https://arxiv.org/pdf/2608.28476) |
| 2026-10-01 | [PoS：Explicit Belief States](https://arxiv.org/abs/2610.01415) | 显式维护世界状态估计与未完成约束，检查一致性、识别无进展循环并采取针对性恢复。 | - | [HF](https://huggingface.co/papers/2610.01415) · [PDF](https://arxiv.org/pdf/2610.01415) |
| 2026-10-08 | [REMORY](https://arxiv.org/abs/2610.11287) | 在文本摘要之外学习有界软记忆 token，补回继续执行所需、但压缩摘要遗漏的信息。 | - | [HF](https://huggingface.co/papers/2610.11287) · [PDF](https://arxiv.org/pdf/2610.11287) |

## 验证、恢复与运行保障

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-08-04 | [Resume Means Resume](https://arxiv.org/abs/2608.03836) | 形式化断点、崩溃、恢复与副作用语义，并用可检查契约定位工作流持久化层的不一致。 | Benchmark | [HF](https://huggingface.co/papers/2608.03836) · [PDF](https://arxiv.org/pdf/2608.03836) |
| 2026-08-14 | [Agentic Transaction](https://arxiv.org/abs/2608.13900) | 借鉴事务的原子性、一致性、隔离性和持久性，组织探索、执行、验证与持久状态。 | - | [HF](https://huggingface.co/papers/2608.13900) · [PDF](https://arxiv.org/pdf/2608.13900) |
| 2026-10-01 | [VeriHarness](https://arxiv.org/abs/2610.00972) | 用环境证据解决多次运行的分歧并挑战错误共识，选择和修订最终产物；验证技能可从失败反馈改进。 | Harness自进化 | [HF](https://huggingface.co/papers/2610.00972) · [PDF](https://arxiv.org/pdf/2610.00972) |

## 具身长程执行

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-09-16 | [GAVEL](https://arxiv.org/abs/2609.19315) | 显式图世界模型编码前置条件、效果和不确定位置，执行前验证、修复计划并减少无效重规划。 | - | [HF](https://huggingface.co/papers/2609.19315) · [PDF](https://arxiv.org/pdf/2609.19315) |
| 2026-09-28 | [NavHarness](https://arxiv.org/abs/2609.34276) | 跨新会话保留地图、任务记录和结构化恢复交接，结合新观测修正经验，支持持续导航。 | Harness自进化 | [HF](https://huggingface.co/papers/2609.34276) · [PDF](https://arxiv.org/pdf/2609.34276) |
| 2026-10-15 | [CarryOn](https://arxiv.org/abs/2610.21453) | 规划环保持用户和场景上下文，执行环监控危险并调用可复用恢复技能，失败反思继续更新技能。 | Harness自进化 | [HF](https://huggingface.co/papers/2610.21453) · [PDF](https://arxiv.org/pdf/2610.21453) |

## 设计研究与相邻路线

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-07-29 | [Filesystem-Based Memory](https://arxiv.org/abs/2607.26637)（相关研究） | 对比文件系统记忆的组织、增长与工具接口，分析长期记忆维护成本和检索效果。 | Harness自进化、Benchmark | [HF](https://huggingface.co/papers/2607.26637) · [PDF](https://arxiv.org/pdf/2607.26637) |
| 2026-07-30 | [Harness-G](https://arxiv.org/abs/2607.27652)（相关研究） | 把检索接口改为证据图上的有限动作选择，显式跟踪检索状态并训练非短视决策。 | - | [HF](https://huggingface.co/papers/2607.27652) · [PDF](https://arxiv.org/pdf/2607.27652) |
| 2026-08-31 | [Agents in the Large / Pera](https://arxiv.org/abs/2608.30478)（理论） | 给持久 Agent 提出以感知与控制为中心的架构，区分单次有界任务和长期服务生命周期。 | - | [HF](https://huggingface.co/papers/2608.30478) · [PDF](https://arxiv.org/pdf/2608.30478) |
| 2026-09-28 | [Marathoner](https://arxiv.org/abs/2609.34378)（相关研究） | 以任务合成、轨迹微调和强化学习训练超长程执行能力，属于模型训练与 Harness 联合使用的路线。 | RSI | [HF](https://huggingface.co/papers/2609.34378) · [PDF](https://arxiv.org/pdf/2609.34378) |
| 2026-10-13 | [EdgeWise](https://arxiv.org/abs/2610.17560)（相关研究） | 本地小模型执行常规步骤，只把关键步骤委派给云端模型，研究长程任务的成本与委派决策。 | - | [HF](https://huggingface.co/papers/2610.17560) · [PDF](https://arxiv.org/pdf/2610.17560) |
