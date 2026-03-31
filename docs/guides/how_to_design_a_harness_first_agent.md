# How To Design A Harness-First Agent

Harness-first 的意思不是先定义 Agent 类型，而是先定义控制层、上下文边界、执行边界和 guardrails，再把 agent 放进去运行。

设计一个新 agent 时，至少要回答：

- 它如何被 control 编排
- 它依赖哪些 context 策略
- 它可以访问哪些 tools 与 execution backend
- 它受哪些 guardrails 约束
