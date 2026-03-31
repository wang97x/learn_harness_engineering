# learn_harness_engineering

以 Harness Engineering 为主线的研究型项目，目标是用 harness-first 的思维搭建 Agent，并参考 DeerFlow 2.0 的结构组织方式。

这个仓库不是通用 Agent 教程仓库，而是围绕一个核心问题展开：

**如果我们不是从“先做一个 Agent”出发，而是从“先搭一个可控、可扩展、可验证的 harness”出发，应该如何组织系统？**

## 当前阶段

当前仓库进入 **single-agent MVP** 阶段。

这意味着：

- 一级分层保持 Harness-first 结构不变
- 二级目录先收敛到最小闭环所需的文件
- 多方案兼容先通过接口和文档表达，不提前铺开大量空目录
- 先验证 `control + runtime + context + tools` 的单 Agent 主流程

## 仓库目标

这个项目主要做三件事：

- 梳理 Harness Engineering 的概念边界、架构思路和设计原则
- 用文档和最小实现一起验证 harness-first 的系统组织方式
- 参考 DeerFlow 2.0 的结构思路，逐步搭建一个 `hello_harness` 参考实现

## 目录结构

```text
learn_harness_engineering/
├─ README.md
├─ docs/
│  ├─ overview/
│  ├─ architecture/
│  ├─ modules/
│  └─ guides/
├─ projects/
│  └─ hello_harness/
│     ├─ pyproject.toml
│     ├─ README.md
│     ├─ hello_harness/
│     │  ├─ control/
│     │  ├─ runtime/
│     │  ├─ context/
│     │  ├─ execution/
│     │  ├─ agents/
│     │  ├─ tools/
│     │  ├─ guardrails/
│     │  ├─ observability/
│     │  └─ shared/
│     ├─ examples/
│     └─ tests/
├─ templates/
└─ scratch/
```

## 顶层职责划分

### `docs/`

只保留 Harness Engineering 直接相关的文档，不放泛化的 Agent 教学内容。

它负责回答：

- harness 是什么，边界在哪里
- harness-first 架构应该怎么分层
- DeerFlow 2.0 对这个项目有哪些结构参考价值
- 每一层如何支持多方案兼容
- 如何扩展 runtime、context、execution、guardrails 等关键子系统

当前分为四类：

- `docs/overview/`
  - 放概览与学习路径
  - 当前包含：`what_is_harness-engineering.md`、`harness_learning_roadmap.md`
- `docs/architecture/`
  - 放整体架构、依赖规则、扩展机制、DeerFlow 映射
  - 当前包含：`harness_architecture.md`、`deerflow2_mapping.md`、`dependency_rules.md`、`extension_model.md`
- `docs/modules/`
  - 逐层解释 control、runtime、context、execution、guardrails、observability 的职责
- `docs/guides/`
  - 只写“如何扩展 harness 某一层”的指南
  - 例如新增 runtime、context strategy、execution backend、guardrail

### `projects/`

放可运行的参考实现，而不是散落的小脚本。

当前只有一个主项目：`projects/hello_harness/`。

后续如果需要对比不同实现路线，也应该以“完整参考实现”的形式新增项目，而不是直接污染 `docs/` 或根目录。

### `templates/`

放文档和实验模板，用来统一沉淀方式。

当前包含：

- `architecture_note.md`
- `experiment_note.md`
- `case_study.md`

### `scratch/`

放临时探索内容、半成品草稿和短期试验文件。

原则是：

- 能进入正式知识体系的内容，最终要迁移到 `docs/`
- 能进入参考实现的内容，最终要迁移到 `projects/hello_harness/`

## `hello_harness` 项目职责划分

`projects/hello_harness/` 是这个仓库里的参考实现骨架，用来承载 Harness-first 的系统设计。

当前阶段是 **single-agent harness MVP**，所以这里保留一级分层，但二级实现先收敛，只保留最小闭环真正需要的文件。

项目内部结构如下：

```text
projects/hello_harness/
├─ pyproject.toml
├─ README.md
├─ hello_harness/
│  ├─ control/
│  ├─ runtime/
│  ├─ context/
│  ├─ execution/
│  ├─ agents/
│  ├─ tools/
│  ├─ guardrails/
│  ├─ observability/
│  └─ shared/
├─ examples/
└─ tests/
```

### `hello_harness/control/`

系统控制面，负责把各子系统组装成一个完整运行流。

当前 MVP 主要职责：

- 编排一次单 Agent 任务执行
- 管理最小生命周期和状态推进
- 控制一次 run 的边界
- 决定何时调用 runtime、context、tools、guardrails

当前只保留：

- `orchestrator.py`

未来如果出现第二种 orchestrator 方案，再拆分出子目录。

### `hello_harness/runtime/`

模型运行时层，负责模型调用、provider 适配和运行时配置。

当前 MVP 主要职责：

- 定义最小 runtime 抽象
- 承载默认 provider 配置
- 为 control 层提供统一调用入口

当前只保留：

- `base.py`

streaming 和多 provider adapter 暂时通过接口预留，等第二种实现真正出现时再拆子目录。

### `hello_harness/context/`

上下文工程层，负责系统“看到什么”。

当前 MVP 主要职责：

- 组装基础输入上下文
- 承载最小 history / memory 入口
- 为单 Agent 构造稳定输入

当前只保留：

- `builder.py`

memory 和 truncation 暂时不展开为独立子目录。

### `hello_harness/execution/`

执行与沙箱层，负责系统“能做什么”。

当前 MVP 主要职责：

- 定义最小执行策略模型
- 约束执行边界
- 为后续 sandbox/backends 扩展保留接口位置

当前只保留：

- `policy.py`

### `hello_harness/agents/`

agent 策略层，负责默认单 Agent 的行为抽象。

当前 MVP 主要职责：

- 定义默认单 Agent 的基础配置
- 在 harness 提供的 runtime、context、tools 和 guardrails 之上运行

当前只保留：

- `base.py`

多 agent strategy 并存不是当前阶段目标。

### `hello_harness/tools/`

工具系统，负责最小工具协议。

当前 MVP 主要职责：

- 定义工具接口
- 为后续内置工具和过滤规则预留扩展方向

当前只保留：

- `protocols.py`

### `hello_harness/guardrails/`

护栏层，负责最小通过/阻断判断。

当前 MVP 主要职责：

- 定义最小 guardrail 结果模型
- 为后续 validator/evaluator 扩展保留统一入口

当前只保留：

- `base.py`

### `hello_harness/observability/`

可观测层，负责最小 trace 记录。

当前 MVP 主要职责：

- 记录一次运行的基础轨迹
- 为后续事件和报告系统预留入口

当前只保留：

- `trace.py`

### `hello_harness/shared/`

共享基础层，负责稳定的跨模块基础内容。

当前内容：

- `errors.py`

规则是：只放真正稳定的基础内容，不把具体实现偷放到这里。

### `projects/hello_harness/examples/`

放最小可运行示例。

当前阶段建议优先补：

- 单 Agent + 单 runtime
- 单 Agent + 最小工具调用
- 单 Agent + 基础 guardrail 校验

### `projects/hello_harness/tests/`

放测试代码。

当前阶段先围绕最小闭环设计测试，而不是一开始铺开所有子系统测试矩阵。

## 设计原则

这个仓库当前最重要的几条原则是：

- Harness-first，而不是 Agent-first
- 当前阶段是 single-agent MVP，而不是 DeerFlow 级复杂编排
- 文档只保留 harness 相关内容
- 一级目录表达职责边界
- 二级目录按需生长，而不是为了未来提前铺开
- 多方案兼容先通过接口和文档定义，等第二种实现落地时再拆目录

## 推荐阅读顺序

1. [docs/overview/what_is_harness-engineering.md](/e:/MySkillsWorkspace/learn_harness_engineering/docs/overview/what_is_harness-engineering.md)
2. [docs/overview/harness_learning_roadmap.md](/e:/MySkillsWorkspace/learn_harness_engineering/docs/overview/harness_learning_roadmap.md)
3. [docs/architecture/harness_architecture.md](/e:/MySkillsWorkspace/learn_harness_engineering/docs/architecture/harness_architecture.md)
4. [docs/architecture/dependency_rules.md](/e:/MySkillsWorkspace/learn_harness_engineering/docs/architecture/dependency_rules.md)
5. [docs/architecture/extension_model.md](/e:/MySkillsWorkspace/learn_harness_engineering/docs/architecture/extension_model.md)
6. [projects/hello_harness/README.md](/e:/MySkillsWorkspace/learn_harness_engineering/projects/hello_harness/README.md)

## 下一步建议

下一阶段最值得补齐的是：

- `hello_harness/control/` 的最小 orchestrator 接口
- `hello_harness/runtime/` 的默认 provider adapter 抽象
- `hello_harness/context/` 的基本 context builder 接口
- `hello_harness/tools/` 的最小工具协议与示例工具
- `hello_harness/guardrails/` 的最小 validator/evaluator 入口
