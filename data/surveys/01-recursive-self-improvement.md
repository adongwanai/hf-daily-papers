# 01 RSI递归自我改进：近三个月研究分类（修订版）

## 阅读说明

- **更新对象**：每轮被保留并带入下一轮的东西（提示、代码、记忆、世界模型、探索策略、训练数据、权重等），取代原版几乎每篇都有的「Harness自进化」标签。
- **层级**：借用综述 [The Last AI Built by Humans](https://huggingface.co/papers/2609.11873) 的 L1–L5 分级，由编者按摘要判定，不是论文自述；两档之间写成「L3/L4」。
- **证据**：【强】多轮闭环加留出或跨域验证；【中】有定量结果，但轮数少或留出验证有限；【弱】仅案例、原型或 RSI 属于命名层面。理论、综述和 Benchmark 不评级。
- **新增**：本版新增的论文在标题后标注「（新增）」。

**L1–L5 层级**

1. L1 改进执行自主：按人定的改进流程执行，被接受的结果延续到后续轮次。
2. L2 改进策略自主：系统自己决定怎么改，目标和验收标准仍来自外部。
3. L3 学习经验自主：系统当前状态决定下一轮获得什么任务、数据或课程。
4. L4 部署与环境适应：记忆、技能或部署组件被保留并改变后续行为，改进流程本身固定。
5. L5 元改进：系统改进的是产生后续改进的机制，如搜索、评估或研究控制策略。

## Harness 与代码递归改进

系统改写自己的提示、代码或 Harness 组件，保留版本成为下一轮被改进的对象。本版新增的 ModularRSI 与 RRSI 都聚焦改进能否泛化到分布外任务。

| 首发日期 | 论文 | 研究重点 | 更新对象 | 层级 | 证据与备注 | 原文 |
| --- | --- | --- | --- | --- | --- | --- |
| 2026/7/17 | [RHI：Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524) | 把 Agent 循环表示为提示规范，利用自身修订历史的成对反馈继续修改，重点是上下文与信息流。 | 提示级 Harness | L2 | 【中、30 个合成 ML 研究任务，几轮迭代即让低推理强度 Agent 超过最高推理强度设置，推理成本最多降 60%。只完成协同演化的前半段，后半段见同团队的 MASS。 | [HF](https://huggingface.co/papers/2607.15524)·[PDF](https://arxiv.org/pdf/2607.15524) |
| 2026/8/7 | [Mendel Gödel Machine](https://arxiv.org/abs/2608.07645) | 从多任务轨迹和不同演化谱系中提取比较证据，持续改写编码 Agent 自身源码。 | Agent 源码 | L2 | 【强】在加性适应度模型下证明新变异方式收敛更快，SWE-bench 与 Polyglot 上验证。 | [HF](https://huggingface.co/papers/2608.07645)·[PDF](https://arxiv.org/pdf/2608.07645) |
| 2026/8/8 | [Ouroboros](https://arxiv.org/abs/2608.08311) | 经审查的工具、提示、上下文组装和核心代码变更成为后续运行时；包含人工治理环节。 | 工具、提示、上下文组装、核心代码 | L4/L5 | 【强】Terminal-Bench 2.1 达 86.74%，OSWorld-Verified 达 90.69%；公开部署 Hope 已持续演化 161 天。基准测评用冻结快照，安全护栏是设计重点。 | [HF](https://huggingface.co/papers/2608.08311)·[PDF](https://arxiv.org/pdf/2608.08311) |
| 2026/8/25 | [Meta^n](https://arxiv.org/abs/2608.24735) | 固定元操作，递归读取下层求解器代码与轨迹，生成新的策略层；通过增加层级拓展改进深度。 | 策略层与辅助函数库 | L5 | 【强】两种骨干、八类 benchmark 上均超过已有自改进 Agent；ARC-AGI-2 上唯一得分高于零。元操作本身不变。 | [HF](https://huggingface.co/papers/2608.24735)·[PDF](https://arxiv.org/pdf/2608.24735) |
| 2026/8/25 | [Recuris：Recursive Experiential-Working Memory Evolution](https://arxiv.org/abs/2608.24876)（新增） | 工作记忆跟踪进度并从经验记忆中选技能；固定的 Meta-Agent 依据执行证据对技能记忆做局部、经验证的更新。 | 技能记忆 | L4 | 【中】4 个长程 benchmark × 10 个模型，37 组中 35 组提升；tau-bench 上 Opus 5 提升 15.6 分至 87.9%。 | [HF](https://huggingface.co/papers/2608.24876)·[PDF](https://arxiv.org/pdf/2608.24876) |
| 2026/9/14 | [ModularRSI](https://arxiv.org/abs/2609.14857)（新增） | 把 Harness 拆成五个功能模块，对比同一任务的成功与失败轨迹，各模块独立演化后合并；演化任务与评测集不相交。 | Harness 模块 | L2 | 【强】TB2.0 从 47.57 到 52.43，SWE-Bench Verified 从 73.40 到 76.45；在 DeepSeek 上演化的 Harness 迁移到 GLM、MiniMax 仍有效。 | [HF](https://huggingface.co/papers/2609.14857)·[PDF](https://arxiv.org/pdf/2609.14857) |
| 2026/9/21 | [RRSI：Regularized Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2609.24972)（新增） | 给 Harness 自改进加正则：退火的编辑预算，critic 筛掉 benchmark 特化提案，pruner 删掉无效改动。 | Harness 组件 | L2 | 【强】8 个 benchmark，演化集最高 +14.1，5 个分布外 benchmark 最高 +4.7；策略 token 比不加正则少 30%。Google。 | [HF](https://huggingface.co/papers/2609.24972)·[PDF](https://arxiv.org/pdf/2609.24972) |
| 2026/9/22 | [AIDE²：AI research agents 的递归自我改进](https://arxiv.org/abs/2609.26457) | 研究 Agent 修改自己的代码，经隐藏评测选择后，保留版本成为下一轮被改进的 Agent。 | 研究 Agent 自身代码 | L5 | 【强】8 天自主运行发现 7 次连续改进，迁移到 4 个留出 benchmark（含分布外的天气预报）；奖励作弊率从 55% 降到 32%。 | [HF](https://huggingface.co/papers/2609.26457)·[PDF](https://arxiv.org/pdf/2609.26457) |
| 2026-10 上旬 | [SO-RSI：Second-Order Problem Solving for RSI in Formal Verification](https://arxiv.org/abs/2610.05701)（新增） | 形式化验证场景：不止于快速修补失败，而是调查工作流为何产生问题、收集区分性证据后再改流程。 | 验证工作流 | L2 | 【中】消融支持探针与记忆的作用。确切首发日期待核。 | [arXiv](https://arxiv.org/abs/2610.05701)·[PDF](https://arxiv.org/pdf/2610.05701) |
| 2026/10/9 | [Harness²](https://arxiv.org/abs/2610.14224) | 任务级递归改进当前 Harness，Harness 级递归再把编辑经验用于更新后续改进机制。 | 任务 Harness + 持续改进 Harness | L5 | 【中】报告的是单步结果：WorkBuddy-Bench 最高 +11.5，JobBench +4.5，LAB +11.8pp。作者与 RRSI 大量重合。 | [HF](https://huggingface.co/papers/2610.14224)·[PDF](https://arxiv.org/pdf/2610.14224) |

## 探索与经验闭环

改进对象是探索策略、记忆或世界模型，已积累的经验决定下一轮去探索什么；底层模型多数保持不变。

| 首发日期 | 论文 | 研究重点 | 更新对象 | 层级 | 证据与备注 | 原文 |
| --- | --- | --- | --- | --- | --- | --- |
| 2026/8/13 | [AQuA：Recursively Self-Improving Quantitative Trading Research Agents](https://arxiv.org/abs/2608.12841)（新增） | 量化研究场景：因子发现与模型研发两个独立系统，各自保留经验证的实验证据来指导后续提案；数据划分、标签与评估器封存在 Agent 可改范围之外。 | 研究记忆与候选提案 | L2 | 【中】加密货币组合验证 IC 约 0.190；美股留出 Sharpe 最高 +2.50，2021–2025 每年为正。附录披露一次前视偏差事故，促成了受限接口设计。 | [arXiv](https://arxiv.org/abs/2608.12841)·[PDF](https://arxiv.org/pdf/2608.12841) |
| 2026/9/14 | [Dream-RSI](https://arxiv.org/abs/2609.14858) | 把历史发现树构造成回放模拟器，评估和改进探索策略，再在线部署以积累新经验。 | 探索策略 | L3 | 【中】4 个领域 9 个任务，质量有竞争力，部分设置下发现效率提升；底层 Agent 不变。 | [HF](https://huggingface.co/papers/2609.14858)·[PDF](https://arxiv.org/pdf/2609.14858) |
| 2026/9/14 | [RSIAgent](https://arxiv.org/abs/2609.15364) | 通过课程、执行与验证 Agent 自主探索环境，保留经验证的因果记忆供后续任务复用。 | 环境因果记忆 | L3/L4 | 【中】免训练；OSWorld-v2 与 Agent's Last Exam 上让 Kimi-K3、GLM-5.3 超过 GPT-6 等闭源模型。记忆构建后冻结复用。 | [HF](https://huggingface.co/papers/2609.15364)·[PDF](https://arxiv.org/pdf/2609.15364) |
| 2026/10/8 | [Memento 3](https://arxiv.org/abs/2610.11794) | 用持续修订的规则手册和可执行世界模型规划行动；更新经忠实性判断与转移回放后保留。 | 规则手册与可执行世界模型 | L4 | 【强】LLM 保持固定；ARC-AGI-3 上通关全部 25 个公开游戏，动作数为人类的 44%。 | [HF](https://huggingface.co/papers/2610.11794)·[PDF](https://arxiv.org/pdf/2610.11794) |
| 2026/10/9 | [RSI-Anything](https://arxiv.org/abs/2610.13912) | 环境反馈驱动策略或工作流更新，并按条件适配预测世界模型，检查更新组件的兼容性。 | 策略/工作流 + 预测世界模型 | L3 | 【中】代码修复成功率 26.3% 到 31.2%；实验室规划五个策略版本从 21.80% 到 46.01%；反应优化 96.15%，贝叶斯优化为 82.16%。 | [HF](https://huggingface.co/papers/2610.13912)·[PDF](https://arxiv.org/pdf/2610.13912) |
| 2026/10/14 | [SwarmRSI](https://arxiv.org/abs/2610.20431) | 科研群体通过实验反馈修改假设与实现，并重组互补程序组件，把实验经验用于后续研究。 | 假设、实现与程序组件 | L3 | 【中】OpenProblems、NatureBench、MLE-Bench Lite 上报告 SOTA；累积的研究经验在留出任务上有效，生物学家复现了其程序。 | [HF](https://huggingface.co/papers/2610.20431)·[PDF](https://arxiv.org/pdf/2610.20431) |

## 模型与 Harness 协同

权重也进入闭环：Harness 或工作流产生的轨迹和诊断结果被用来训练下一版模型。这一类证据差距最大，MASS 与 Frontis-MA1 最扎实，HELIX、NeoHorse-1、ScienceBuddy 的闭环尚未完整跑通。

| 首发日期 | 论文 | 研究重点 | 更新对象 | 层级 | 证据与备注 | 原文 |
| --- | --- | --- | --- | --- | --- | --- |
| 2026/7/30 | [Frontis-MA1 / OpenMLE](https://arxiv.org/abs/2607.28568) | 训练 Draft、Improve、Debug、Crossover 四种程序演化算子，再组合进长程搜索，学习与演化处于同一循环。 | 算子权重 + 搜索框架 | L2 | 【强】MLE-Bench Lite 奖牌均值 39.39% 到 60.61%，Evo-Max 达 71.21%；留出的 NatureBench Lite 上模型与框架都能迁移。权重、数据与全栈开源。本版从「相关研究」移入。 | [HF](https://huggingface.co/papers/2607.28568)·[PDF](https://arxiv.org/pdf/2607.28568) |
| 2026/8/14 | [HELIX：Model-Harness Co-evolution for RSI](https://arxiv.org/abs/2608.13951)（新增） | build–update–rebuild：先为固定模型演化 Harness，用经验证的轨迹更新模型，再按新模型重建 Harness。 | Harness 组合 + 模型训练数据 | L2 | 【弱】只跑了一轮代码修复演化：最佳固定 Harness 覆盖率比 Pi 高 4.0%，组合覆盖最多高 58.0%。未实际训练更新后的模型，循环只完成一半。 | [arXiv](https://arxiv.org/abs/2608.13951)·[PDF](https://arxiv.org/pdf/2608.13951) |
| 2026/9/8 | [NeoHorse-1](https://arxiv.org/abs/2609.08183) | 路由与能力评估反馈决定下一轮训练数据配比，形成评估、选择、更新闭环的系统原型。 | 训练数据配比 + 权重 | L3 | 【弱】作者自称初步原型；4B 宏平均 58.94 到 64.87，9B 从 65.60 到 69.04，未展示多轮迭代。 | [HF](https://huggingface.co/papers/2609.08183)·[PDF](https://arxiv.org/pdf/2609.08183) |
| 2026/9/15 | [ScienceBuddy](https://arxiv.org/abs/2609.17523) | 内环在冻结模型下改进 Harness，外环利用改进后的 Harness 做强化学习；以科研工作区案例展示双层迭代。 | Harness（内环）+ 权重（外环） | L3 | 【弱】只给出案例研究，没有定量对比，偏产品发布。 | [HF](https://huggingface.co/papers/2609.17523)·[PDF](https://arxiv.org/pdf/2609.17523) |
| 2026/10/8 | [MASS：RSI through Multi-Agent Self-Supervision](https://arxiv.org/abs/2610.12176)（新增） | 单个基座模型提出、执行并自评多 Agent 工作流，经演化搜索优化后在自生成轨迹上 SFT；改进后的模型又成为更好的优化器和评估器。 | 工作流 + 权重 | L5 | 【强】Qwen3.6-27B 跑两轮，四个开放式 benchmark 上单位输出 token 性能为基座的 1.2–1.6 倍；多 Agent 轨迹训练出的学生胜过用 1.4 倍 token 训练的单 Agent 学生。与 RHI 同团队，补上其循环后半段。 | [arXiv](https://arxiv.org/abs/2610.12176)·[PDF](https://arxiv.org/pdf/2610.12176) |
| 2026/10/9 | [ClawLoop](https://arxiv.org/abs/2610.14118) | 在 Harness 环境内循环生成任务、训练模型和诊断能力；以训练任务与权重为主要更新对象。 | 训练任务 + 权重 | L3 | 【中】不依赖外部教师模型；Qwen3.6-27B 在 SkillsBench、Claw-Eval-Live、ClawGym-Bench 上持续提升，迭代出的任务迁移到 4B、9B 小模型仍有收益。 | [HF](https://huggingface.co/papers/2610.14118)·[PDF](https://arxiv.org/pdf/2610.14118) |
| 2026/10/11 | [RSIPO](https://arxiv.org/abs/2610.15772) | 策略从完成轨迹提取技能并学习技能生成，技能与策略在训练中共同演化。 | 技能 + 策略权重 | L1 | 【弱】实质是 agentic RL 的信用分配与技能共演化，RSI 偏命名层面；ALFWorld 98.6% 已接近饱和。 | [HF](https://huggingface.co/papers/2610.15772)·[PDF](https://arxiv.org/pdf/2610.15772) |
| 2026/10/15 | [Terminal-RSI](https://arxiv.org/abs/2610.22192) | 交替执行已验证轨迹的递归重写和继承 critic 的策略精炼，改进对象主要是轨迹与策略权重。 | 轨迹 + 策略权重 | L1 | 【中】五阶段 RSR 与 RPR 交替训练，Terminal-Bench 2.1 达 86.52%；更接近分阶段迭代自训练。 | [HF](https://huggingface.co/papers/2610.22192)·[PDF](https://arxiv.org/pdf/2610.22192) |

## 具身与物理 RSI

本版新开的板块：试错昂贵且不可逆，两篇都把闭环放在仿真或局部恢复监督里。配套综述《Who Improves the Robot?》见「概念、理论与综述」。

| 首发日期 | 论文 | 研究重点 | 更新对象 | 层级 | 证据与备注 | 原文 |
| --- | --- | --- | --- | --- | --- | --- |
| 2026/9/30 | [EmbodiRSI](https://arxiv.org/abs/2609.38905)（新增） | real-to-sim-to-real：从部署场景构建任务专属仿真，在仿真里迭代改进策略后迁回真机；执行反馈决定下一轮采集什么数据。 | 操作策略权重 + 仿真数据 | L3 | 【中】3 个桌面环境 14 个子任务，两轮更新后仿真成功率 50.4% 到 83.5%；每个子任务 400 条仿真轨迹加 10 条真机轨迹，真机成功率 83.1%，高于用 200 条真机示教的 75.0%。 | [arXiv](https://arxiv.org/abs/2609.38905)·[PDF](https://arxiv.org/pdf/2609.38905) |
| 2026/10/4 | [RSI of Visuomotor Policies through Local Recovery Supervision](https://arxiv.org/abs/2610.05151)（新增） | 把 RSI 表述为「审计当前策略、收集局部恢复监督、更新参数、再审计」的循环，由受物理规格约束的工具教师提供恢复示范。 | 视觉运动策略权重 | L3 | 【待评】作者强调这是改进流程，不保证单调提升；定量结果尚未细读。 | [arXiv](https://arxiv.org/abs/2610.05151)·[PDF](https://arxiv.org/pdf/2610.05151) |

## Benchmark 与评测

五项评测的结论都偏保守：当前 Agent 能从反馈中局部改进，但改进不稳定，也很少触及模型的学习方式。标「相关」的两项评测的是自改进或 AI 研发能力，并未直接以 RSI 为题。



## 概念、理论与综述

两篇定量模型（Recursive Criticality、Economics of RSI）给出了自我放大的门槛条件，三篇综述各自提出分级或分类，GAI 给出形式化定义。

| 首发日期 | 论文 | 类型 | 核心观点 | 原文 |
| --- | --- | --- | --- | --- |
| 2026/8/31 | [Recursive Criticality of AI Self-Improvement](https://arxiv.org/abs/2609.00137) | 理论 | 用递归再生数 R_AI 刻画研发反馈强度、周期与研究难度：R_AI > 1 时改进跨开发周期放大；跨机构共享的改进可以让整个生态自我放大。arXiv 编号为 2609，但首发于 8 月 31 日。 | [HF](https://huggingface.co/papers/2609.00137)·[PDF](https://arxiv.org/pdf/2609.00137) |
| 2026/9/10 | [The Last AI Built by Humans](https://arxiv.org/abs/2609.11873) | 综述 | 提出本表使用的 L1–L5 自主性层级，并考察科学发现、具身智能、软件工程中的 RSI；配套仓库按层级整理了数百篇相关工作。 | [HF](https://huggingface.co/papers/2609.11873)·[PDF](https://arxiv.org/pdf/2609.11873) |
| 2026/9/11 | [Generalized Agent Iteration](https://arxiv.org/abs/2609.13406) | 理论 | 用「改进机制是否属于 Agent 本身」和「评价标准是否锚定在外部」两条轴，把广义策略迭代与 RSI 纳入同一框架，并把现有系统放到同一坐标中比较。 | [HF](https://huggingface.co/papers/2609.13406)·[PDF](https://arxiv.org/pdf/2609.13406) |
| 2026/9/14 | [The Economics of Recursive Self-Improvement](https://arxiv.org/abs/2609.15802)（新增） | 经济学模型 | METR 牵头、九位经济学家合著：净加速取决于各反馈环弹性之积，并区分窄能力（AI 研发 benchmark）与宽能力；粗略校准显示反馈环尚不足以带来自持加速，但在增强。 | [arXiv](https://arxiv.org/abs/2609.15802)·[PDF](https://arxiv.org/pdf/2609.15802) |
| 2026/10/10 | [From Existing Methods to New Research Ideas: Two Perspectives on RSI](https://arxiv.org/abs/2610.14625)（新增） | 综述 | 梳理让语言 Agent 保留参数、记忆、技能与代码改动的方法，并回顾在线、离线、离线到在线三种设置下的评测。 | [arXiv](https://arxiv.org/abs/2610.14625)·[PDF](https://arxiv.org/pdf/2610.14625) |
| 2026/10/13 | [Who Improves the Robot? Toward Physical RSI](https://arxiv.org/abs/2610.18842)（新增） | 综述（具身） | 提出 L0–L5 框架，L5 留给经独立验证的递归增益；结论是现有文献尚未展示该定义下的物理 RSI。 | [arXiv](https://arxiv.org/abs/2610.18842)·[PDF](https://arxiv.org/pdf/2610.18842) |

## 任务内迭代（相关研究）

两篇都以 RSI 为题，但迭代的对象是当前任务的解，不是系统本身，因此不计入主线。

| 首发日期 | 论文 | 研究重点 | 证据与备注 | 原文 |
| --- | --- | --- | --- | --- |
| 2026/7/23 | [AREX](https://arxiv.org/abs/2607.21461) | 内环研究、外环按约束核验并继续修正答案；学习一个压缩上下文的工具来维持长程迭代。 | BAAI；4B 与 122B-A10B 两个模型，BrowseComp 等基准上优于同规模基线，权重开源。 | [HF](https://huggingface.co/papers/2607.21461)·[PDF](https://arxiv.org/pdf/2607.21461) |
| 2026/9/29 | [AREX-2](https://arxiv.org/abs/2609.38288) | 用机器学习与算法编程中合成的长程反思轨迹训练 Agent，使其在测试时持续优化解。 | 论文把自改进定义为测试时迭代优化一个解；MLE-bench Lite 81.8、BrowseComp 84.0，轮次预算增加时仍持续提升。 | [HF](https://huggingface.co/papers/2609.38288)·[PDF](https://arxiv.org/pdf/2609.38288) |
