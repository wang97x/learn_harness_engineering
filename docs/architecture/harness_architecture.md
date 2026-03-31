# Harness Architecture

`hello_harness` 采用 Harness-first 架构。核心思想不是围绕单个 Agent 类型展开，而是先定义控制层，再把 agent、tool、memory、sandbox、guardrails 组织进同一个系统。

## 当前阶段：先做单 Agent MVP

当前阶段的目标不是直接进入 DeerFlow 风格的复杂编排，而是先验证一个单 Agent 的最小闭环。

这意味着：

- 一级分层保持不变
- 二级实现先收敛到最小必要文件
- 多方案兼容先通过接口和文档表达
- 等第二种实现真正出现时，再拆出对应子目录

## 核心分层

- `control/`：编排、生命周期、状态推进、会话控制
- `runtime/`：模型调用、provider 抽象、基础运行时配置
- `context/`：基础上下文构建与后续 memory/truncation 扩展入口
- `execution/`：最小执行策略、权限边界与后续 sandbox 扩展入口
- `agents/`：默认单 Agent 的行为抽象
- `tools/`：工具协议与最小工具系统入口
- `guardrails/`：最小校验、评测和 gate 入口
- `observability/`：最小 trace 记录
- `shared/`：类型、错误、配置、通用工具

## 关键原则

- control 负责组装全局
- 每一层都要兼容多个方案
- 顶层目录表达职责，而不是绑定单一实现
- agent 是系统中的一层，不是整个架构中心
- 当前阶段优先最小闭环，而不是预铺复杂目录
