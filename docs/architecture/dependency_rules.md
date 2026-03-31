# Dependency Rules

`hello_harness` 的依赖方向必须保持清晰。

## 允许的主方向

- `control` 依赖 `runtime/context/execution/tools/guardrails/observability/agents/shared`
- `agents` 可以依赖 `runtime/context/tools/guardrails/observability/shared`
- `runtime/context/execution/tools/guardrails/observability` 可以依赖 `shared`

## 不建议的方向

- `shared` 依赖其他层
- `runtime` 依赖具体 `agents`
- `guardrails` 依赖具体 `agents`
- 让某个 provider 的实现反向污染顶层目录
