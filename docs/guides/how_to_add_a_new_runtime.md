# How To Add A New Runtime

新增 runtime 方案时，应放在 `runtime/` 内部的实现层，而不是改写上层目录结构。

新增前先确认：

- 抽象接口是否已经稳定
- 新方案是否能被 control 层无感切换
- 是否支持 trace 与错误归因
