# hello_harness

一个 **single-agent harness MVP** 的参考实现骨架，用来验证如何以 Harness-first 的方式搭建 Agent 系统，并逐步参考 DeerFlow 2.0 的结构思路演进。

## 当前阶段

当前重点不是模仿 DeerFlow 的复杂编排，而是先跑通一个最小闭环：

1. `control` 组织一次运行
2. `context` 构造输入上下文
3. `runtime` 执行模型请求
4. `tools` 提供最小工具协议
5. `guardrails` 做最小通过/阻断判断
6. `observability` 记录最小 trace

## 主包结构

- `control/`：单 Agent orchestrator 与最小控制流
- `runtime/`：基础 runtime 抽象与默认 provider 接口
- `context/`：基础 context builder
- `execution/`：最小执行策略与边界模型
- `agents/`：默认单 Agent 配置与行为抽象
- `tools/`：最小工具协议
- `guardrails/`：最小 guardrail 结果与入口
- `observability/`：最小 trace 记录
- `shared/`：共享类型与错误

## 为什么二级目录先收敛

多 provider、多 strategy、多 backend、多 evaluator 是后续阶段目标，但在 single-agent MVP 阶段，提前铺开大量空目录会增加认知负担。

因此当前采取的策略是：

- 保留 Harness-first 一级分层
- 二级目录按需生长
- 多方案兼容先通过接口和文档定义
- 第二种实现真正出现时，再拆分对应子目录
