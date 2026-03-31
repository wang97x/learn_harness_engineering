# Extension Model

`hello_harness` 的长期目标仍然是支持多方案兼容，但在 single-agent MVP 阶段，不再通过大量空目录来提前表达扩展性。

## 当前扩展规则

- 第一阶段先定义抽象文件和最小默认实现
- 第二阶段出现第二种实现时，再拆对应子目录
- 优先使用 adapter、strategy、registry、factory 组织多方案
- 不把某个 provider 或单一策略抬升为顶层命名

## 为什么先收敛目录

如果在 MVP 阶段就提前铺开过多的 `adapters/`、`strategies/`、`validators/`、`backends/` 目录，仓库会显得像已经进入多方案阶段，但实际上还没有稳定的第二种实现。

因此当前策略是：

- 目录先收敛
- 接口先保留
- 文档先说明
- 子目录按需生长

## 后续何时拆子目录

当满足下面任一条件时，再把某层拆出二级实现目录：

- 同一层出现第二种稳定实现
- 同一层开始有明显的 provider 差异
- 同一层需要独立测试矩阵
- 同一层的文件开始承担两种以上清晰分离的职责

## 典型未来扩展点

- `runtime/`：多模型 adapter、多 streaming 方案
- `context/`：多 memory、多 truncation 策略
- `execution/`：多 sandbox backend、多权限 policy
- `guardrails/`：多 validator、多 evaluator、多 gate
- `agents/`：多 agent strategy
