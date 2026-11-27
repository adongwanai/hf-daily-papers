# Harness自进化：近三个月研究分类

时间范围：2026-07-17 至 2026-10-17。资料截至 2026-10-16。收录 43 篇。

研究 Agent 外部执行系统如何从经验中持续更新，涵盖提示、工具接口、技能、记忆、工作流、控制逻辑，以及变更的评估、保留和复用。

按主要研究贡献归档，交叉方向单独标注；日期为 arXiv 首发日期。

## 模型与技能共同演化

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-07-24 | [Skill Self-Play](https://arxiv.org/abs/2607.22529) | 提议者、求解者和技能控制器共同训练，依据执行反馈扩展动态技能库。 | RSI | [HF](https://huggingface.co/papers/2607.22529) · [PDF](https://arxiv.org/pdf/2607.22529) |
| 2026-07-29 | [SkillRise](https://arxiv.org/abs/2607.26784) | 在关联任务序列中交替求解与整理技能文档，用后续任务收益训练技能整理策略。 | 长程Harness | [HF](https://huggingface.co/papers/2607.26784) · [PDF](https://arxiv.org/pdf/2607.26784) |
| 2026-08-31 | [WHALE](https://arxiv.org/abs/2609.00196) | 交替更新模型参数与可执行 Harness，研究阶段切换及两类更新之间的适配关系。 | RSI | [HF](https://huggingface.co/papers/2609.00196) · [PDF](https://arxiv.org/pdf/2609.00196) |
| 2026-09-08 | [Co-Evolving Harnesses and Models](https://arxiv.org/abs/2609.09134) | 先演化 Harness，再只纠正弱模型自身轨迹中的失败回合，避免完整模仿破坏模型与 Harness 的适配。 | RSI | [HF](https://huggingface.co/papers/2609.09134) · [PDF](https://arxiv.org/pdf/2609.09134) |
| 2026-10-01 | [FloWright](https://arxiv.org/abs/2610.01026) | 用层次化结构奖励训练工作流生成与执行角色，让多个角色共同演化，而非只优化工作流生成器。 | RSI | [HF](https://huggingface.co/papers/2610.01026) · [PDF](https://arxiv.org/pdf/2610.01026) |
| 2026-10-07 | [SkillForge](https://arxiv.org/abs/2610.09832) | 技能在试用、活跃、稳定和退休状态间流转，与策略训练同步变异、稳定或退出。 | RSI | [HF](https://huggingface.co/papers/2610.09832) · [PDF](https://arxiv.org/pdf/2610.09832) |

## 技能、记忆与工作流

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-07-28 | [DecoEvo](https://arxiv.org/abs/2607.25675) | 共同演化求解技能与评分规则生成技能，并把评分规则更新目标与求解器总分分离。 | RSI | [HF](https://huggingface.co/papers/2607.25675) · [PDF](https://arxiv.org/pdf/2607.25675) |
| 2026-08-03 | [RoMeRL](https://arxiv.org/abs/2608.02508) | 将增长的轨迹效用压缩成固定维度记忆状态，持续替换内容并减轻无关记忆被错误奖励的问题。 | 长程Harness | [HF](https://huggingface.co/papers/2608.02508) · [PDF](https://arxiv.org/pdf/2608.02508) |
| 2026-08-13 | [SkillEvo](https://arxiv.org/abs/2608.13120) | 用多轮用户模拟暴露持续出现的技能缺陷，以独立治理层修复事实退化和结构膨胀。 | - | [HF](https://huggingface.co/papers/2608.13120) · [PDF](https://arxiv.org/pdf/2608.13120) |
| 2026-08-25 | [Recuris](https://arxiv.org/abs/2608.24876) | 工作记忆跟踪当前状态，经验记忆供给技能；固定元 Agent 依据执行证据做验证门控的技能更新。 | RSI、长程Harness | [HF](https://huggingface.co/papers/2608.24876) · [PDF](https://arxiv.org/pdf/2608.24876) |
| 2026-08-27 | [WikiSkill](https://arxiv.org/abs/2608.27454) | 区分原始经验、持久知识库与可执行技能，持续把经验固化为知识，再用于下一轮技能演化。 | RSI | [HF](https://huggingface.co/papers/2608.27454) · [PDF](https://arxiv.org/pdf/2608.27454) |
| 2026-09-08 | [Procedural Graphs](https://arxiv.org/abs/2609.09153) | 用成功与失败轨迹对比修改程序图的拓扑与属性，经验证后保留，指导下一步行动。 | 长程Harness | [HF](https://huggingface.co/papers/2609.09153) · [PDF](https://arxiv.org/pdf/2609.09153) |
| 2026-09-18 | [GraphSkillEvo](https://arxiv.org/abs/2609.21749) | 把技能写成带条件转移的图，再通过种群变异与交叉搜索可复用工作流。 | - | [HF](https://huggingface.co/papers/2609.21749) · [PDF](https://arxiv.org/pdf/2609.21749) |
| 2026-09-29 | [Meta-Skills for Harness Design](https://arxiv.org/abs/2609.38143) | Builder 从 Target 执行反馈学习元技能，在未见任务中构造执行支持；测试时技能库被冻结。 | RSI | [HF](https://huggingface.co/papers/2609.38143) · [PDF](https://arxiv.org/pdf/2609.38143) |
| 2026-10-01 | [Inherit-MAS](https://arxiv.org/abs/2610.02396) | 依据执行反馈局部修改多 Agent 工作流，并在完整请求与上下文相同时继承已执行结果。 | 长程Harness | [HF](https://huggingface.co/papers/2610.02396) · [PDF](https://arxiv.org/pdf/2610.02396) |
| 2026-10-04 | [EVISKILL](https://arxiv.org/abs/2610.05030) | 将观察保存在可回放证据卡中，为技能编辑绑定依据，并用定向重执行与全局验证决定是否保留。 | Benchmark | [HF](https://huggingface.co/papers/2610.05030) · [PDF](https://arxiv.org/pdf/2610.05030) |
| 2026-10-05 | [PrisMem](https://arxiv.org/abs/2610.06361) | 按能力维度诊断和演化可执行记忆程序，再从配对轨迹差异整合互补改进。 | 长程Harness | [HF](https://huggingface.co/papers/2610.06361) · [PDF](https://arxiv.org/pdf/2610.06361) |
| 2026-10-08 | [ReHarness](https://arxiv.org/abs/2610.12668) | 严格在线任务流中，用当前轨迹反向修订本轮检索到的旧反思，纠正过时或过度泛化的经验。 | 长程Harness | [HF](https://huggingface.co/papers/2610.12668) · [PDF](https://arxiv.org/pdf/2610.12668) |

## 完整 Harness 搜索

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-07-31 | [DarwinX](https://arxiv.org/abs/2608.07545) | 在冻结模型下选择、保留与重组 Harness 种群，以覆盖扩展且不回退为变更准入条件。 | RSI | [HF](https://huggingface.co/papers/2608.07545) · [PDF](https://arxiv.org/pdf/2608.07545) |
| 2026-08-09 | [Hierarchical Self-Improvement](https://arxiv.org/abs/2608.08466) | 任务 Harness、修改它的演化器及元演化器分层更新，最外层锚点保持固定。 | RSI | [HF](https://huggingface.co/papers/2608.08466) · [PDF](https://arxiv.org/pdf/2608.08466) |
| 2026-08-24 | [AutoSaddler](https://arxiv.org/abs/2608.23041) | 基于失败轨迹诊断，生成局部代码补丁并由验证选择持久更新，强调泛化而非单条轨迹修补。 | 长程Harness | [HF](https://huggingface.co/papers/2608.23041) · [PDF](https://arxiv.org/pdf/2608.23041) |
| 2026-09-26 | [PluginRSI](https://arxiv.org/abs/2609.32423) | 将 Harness 拆成可独立改进的插件并积累到共享库，再重组用于新任务的 Harness。 | RSI | [HF](https://huggingface.co/papers/2609.32423) · [PDF](https://arxiv.org/pdf/2609.32423) |
| 2026-09-29 | [MILO](https://arxiv.org/abs/2609.38349) | 联合演化完整 Harness 与发现它的搜索策略，利用谱系记忆、岛式搜索和编排器调整探索。 | RSI | [HF](https://huggingface.co/papers/2609.38349) · [PDF](https://arxiv.org/pdf/2609.38349) |

## 场景化 Harness 演化

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-08-13 | [AutoDesign](https://arxiv.org/abs/2608.13560) | 元优化器利用 rollout 反馈改进设计 Harness，实例任务为论文到海报的长程生成。 | RSI、长程Harness | [HF](https://huggingface.co/papers/2608.13560) · [PDF](https://arxiv.org/pdf/2608.13560) |
| 2026-09-15 | [EvoSkill-GUI](https://arxiv.org/abs/2609.17653) | 部署期间根据 GUI 执行反馈修订技能包中的计划、定位与恢复规则，并在后续相关任务复用。 | 长程Harness | [HF](https://huggingface.co/papers/2609.17653) · [PDF](https://arxiv.org/pdf/2609.17653) |
| 2026-09-29 | [Video-RSI](https://arxiv.org/abs/2609.37950) | Agent 重访原视频检验失败解释，再修改证据获取与处理 Harness，同时考虑准确性与视觉成本。 | RSI | [HF](https://huggingface.co/papers/2609.37950) · [PDF](https://arxiv.org/pdf/2609.37950) |
| 2026-10-01 | [GUI-HARVEST](https://arxiv.org/abs/2610.00948) | 对齐意图、执行动作与前后截图，通过重复运行和跨任务证据定位缺陷，生成受限运行时代码修改。 | 长程Harness | [HF](https://huggingface.co/papers/2610.00948) · [PDF](https://arxiv.org/pdf/2610.00948) |
| 2026-10-06 | [EMHO](https://arxiv.org/abs/2610.08432) | 固定具身模型，通过轨迹修改进度监控、视觉工具、观测解释与失败处理，并整合跨子任务改进。 | 长程Harness | [HF](https://huggingface.co/papers/2610.08432) · [PDF](https://arxiv.org/pdf/2610.08432) |
| 2026-10-11 | [ViewCraft](https://arxiv.org/abs/2610.15915) | 共同演化可执行证据接口和阅读程序，用失败轨迹、回放与配对评估选择可复用变化。 | - | [HF](https://huggingface.co/papers/2610.15915) · [PDF](https://arxiv.org/pdf/2610.15915) |

## 演化效率与泛化

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-08-20 | [Task-CoEvolve](https://arxiv.org/abs/2608.20169) | 随 Harness 候选差异动态选择有区分力的验证任务，并校正抽样概率来比较整体性能。 | Benchmark | [HF](https://huggingface.co/papers/2608.20169) · [PDF](https://arxiv.org/pdf/2608.20169) |
| 2026-08-25 | [StarHarness](https://arxiv.org/abs/2608.24804) | 按失败行为分层构造演化任务，隔离提议、选择和测试数据，搜索企业环境中的提示、工具与控制结构。 | RSI | [HF](https://huggingface.co/papers/2608.24804) · [PDF](https://arxiv.org/pdf/2608.24804) |
| 2026-09-10 | [COBRA-Skills](https://arxiv.org/abs/2609.11682) | 将技能优化视为预算受限的序贯搜索，利用上下文 bandit 分配评测并由执行证据修改技能。 | - | [HF](https://huggingface.co/papers/2609.11682) · [PDF](https://arxiv.org/pdf/2609.11682) |
| 2026-09-14 | [ModularRSI](https://arxiv.org/abs/2609.14857) | 将循环、工具、观测、上下文与结束检测分模块演化，以跨任务对比证据和独立任务检验泛化。 | RSI | [HF](https://huggingface.co/papers/2609.14857) · [PDF](https://arxiv.org/pdf/2609.14857) |
| 2026-09-21 | [RRSI](https://arxiv.org/abs/2609.24972) | 用编辑预算、批评器与剪枝器约束递归 Harness 搜索，减少基准过拟合和无效复杂度。 | RSI | [HF](https://huggingface.co/papers/2609.24972) · [PDF](https://arxiv.org/pdf/2609.24972) |
| 2026-10-01 | [ActiveSaddler](https://arxiv.org/abs/2610.00906) | 把重复失败抽象为动态课程目标，依据潜在学习进展选择下一批驱动 Harness 优化的场景。 | RSI | [HF](https://huggingface.co/papers/2610.00906) · [PDF](https://arxiv.org/pdf/2610.00906) |
| 2026-10-09 | [Cortex](https://arxiv.org/abs/2610.14216) | 把开发者纠正变成回放任务，反复比较规则增删前后的效果；摘要明确报告强模型与真实项目上的局限。 | Benchmark | [HF](https://huggingface.co/papers/2610.14216) · [PDF](https://arxiv.org/pdf/2610.14216) |

## 安全与恢复约束

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-08-28 | [EvoUndo](https://arxiv.org/abs/2608.28363) | 研究自修改在反事实状态下能否恢复，把恢复表示、验证与回滚能力纳入演化约束。 | Benchmark | [HF](https://huggingface.co/papers/2608.28363) · [PDF](https://arxiv.org/pdf/2608.28363) |
| 2026-09-05 | [EvoSafeHarness](https://arxiv.org/abs/2609.05903) | 为固定模型和目标领域联合搜索自然语言安全策略与执行代码，筛除针对基准的特例规则。 | Benchmark | [HF](https://huggingface.co/papers/2609.05903) · [PDF](https://arxiv.org/pdf/2609.05903) |

## 理论、综述与基础组件

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-08-04 | [Self-Evolving Coding Agents](https://arxiv.org/abs/2608.03392)（综述） | 按演化对象、发生时机和软件执行证据梳理编码 Agent 自进化，并讨论维护、安全与过拟合。 | RSI | [HF](https://huggingface.co/papers/2608.03392) · [PDF](https://arxiv.org/pdf/2608.03392) |
| 2026-08-10 | [Co-Evolution in Agentic Systems](https://arxiv.org/abs/2608.10299)（综述） | 按 Agent 间、Agent 与环境、元机制三个层次梳理协同演化。 | RSI | [HF](https://huggingface.co/papers/2608.10299) · [PDF](https://arxiv.org/pdf/2608.10299) |
| 2026-08-11 | [SkillZip](https://arxiv.org/abs/2608.11079)（相关研究） | 通过结构共享压缩持续增长的技能，保持触发条件、执行流程与输出契约，支持技能库长期维护。 | 长程Harness | [HF](https://huggingface.co/papers/2608.11079) · [PDF](https://arxiv.org/pdf/2608.11079) |
| 2026-09-21 | [Harness-Zero](https://arxiv.org/abs/2609.24974)（相关研究） | 把专用 Harness 诱导的行为蒸馏到模型权重，部署时移除专用 Harness；归为协同设计参考。 | RSI | [HF](https://huggingface.co/papers/2609.24974) · [PDF](https://arxiv.org/pdf/2609.24974) |
| 2026-10-13 | [Self-Evolving Agent Harness](https://arxiv.org/abs/2610.18813)（理论） | 形式化冻结权重下的持久 Harness 修订，讨论更新目标、准入机制、验证与条件性理论界限。 | RSI、Benchmark | [HF](https://huggingface.co/papers/2610.18813) · [PDF](https://arxiv.org/pdf/2610.18813) |
