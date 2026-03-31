# DeerFlow 2.0 Mapping

这个项目参考 DeerFlow 2.0 的结构思路，但不追求目录或接口一比一复刻。

## 我们借鉴的内容

- 明确的分层与控制流
- 把编排看作一等公民
- 把运行、上下文、执行和观测拆成独立能力层
- 通过组合而不是堆叠脚本来构建 Agent 系统

## 我们的调整

- 仓库主线改为 Harness Engineering
- 文档只保留 harness 相关内容
- `agents/` 作为被 harness 驱动的能力层
- `guardrails/` 和 `execution/` 被明确提升为核心层
