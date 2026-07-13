# Implementation Status

- [x] 初始化仓库与 Docker
- [x] 建立数据库模型与迁移
- [x] 实现 Provider Protocol
- [x] 实现 TushareProvider
- [x] 实现 AkShareProvider
- [x] 实现交易日与历史回填
- [x] 实现数据质量检查
- [x] 实现 CN_SMA
- [x] 实现 AMV-V1
- [x] 实现 MA60 与斜率
- [x] 实现 MACD
- [x] 实现大盘 scope
- [x] 实现 AI 股票池快照
- [x] 实现 AI 自建指数
- [x] 实现 AI scope
- [x] 实现规则分类
- [x] 实现评分与原因
- [x] 实现回测
- [x] 实现 API
- [x] 实现前端
- [x] 实现校准导入
- [x] 实现校准引擎
- [x] 编写测试
- [x] 编写 README
- [x] 完成 Docker Compose 验收

## Current delivery

Initial MVP scaffold with deterministic in-memory demo data, provider abstraction, indicator/signal/backtest/calibration engines, FastAPI routes, Next.js dashboard shell, Docker Compose, Alembic base migration, and unit tests. Production data ingestion is isolated behind providers and requires tokens/configuration before live operation.
