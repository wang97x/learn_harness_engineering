# Harness Learning Roadmap

这个仓库的学习路线不是“先学某个 Agent 框架”，而是逐步建立 Harness Engineering 的控制层思维。

## 第一阶段：建立概念边界

- 什么是 harness
- 为什么 harness 不等于 eval runner
- Harness Engineering 和 Agent Engineering 的边界

建议先读：

- `what_is_harness-engineering.md`
- `../architecture/harness_architecture.md`

## 第二阶段：理解系统分层

重点理解六层：

- control
- runtime
- context
- execution
- guardrails
- observability

同时明确一条主线：agent 由 harness 驱动，而不是让 agent 反过来主导整个系统。

## 第三阶段：理解多方案兼容

每一层都应先定义稳定接口，再允许多种实现并存。

例如：

- runtime 可以兼容多个模型适配器
- context 可以兼容多种 memory 策略
- execution 可以兼容多种 sandbox backend
- guardrails 可以兼容多种校验与评测机制

## 第四阶段：进入参考实现

在 `projects/hello_harness/` 中，从最小接口开始搭建：

- control 负责组装全局
- agents 作为被驱动的行为单元
- tools、context、execution、guardrails 作为可替换子系统

## 第五阶段：向 DeerFlow 风格增强演进

后续逐步引入：

- 更强的编排能力
- 更细的上下文与记忆管理
- 更严格的执行边界
- 更完整的可观测与护栏
