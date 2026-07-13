# 活跃市值趋势检测平台

单一 Web 应用，顶部切换「大盘」与「AI 板块」，使用同一套 AMV + MA60 + MA60 斜率 + MACD 零轴状态分析引擎。系统是市场状态检测与研究工具，不直接输出买入/卖出指令，不承诺收益。

## 已实现的 MVP 骨架

- FastAPI 后端：Dashboard、Series、Signals、Calibration、Data Health API。
- 指标引擎：通达信兼容 `CN_SMA`、AMV-V1、MA、MA60 斜率、MACD、V2 `winner_at_price` 辅助函数。
- 信号与评分：显式状态优先级、结构化 reasons、评分组件拆解。
- Provider 层：Tushare 主数据源、AKShare 降级数据源、交易所成交额校验函数。
- 数据库：PostgreSQL schema 与 Alembic 初始迁移。
- 前端：Next.js 页面，支持「大盘 / AI 板块」切换、状态卡、结论依据、数据质量与风险提示。
- 测试：核心指标、状态优先级和评分单元测试。

## 快速启动

```bash
cp .env.example .env
docker compose up --build
```

- 前端：http://localhost:3000
- 后端：http://localhost:8000/docs

## 本地后端测试

```bash
cd backend
pip install -e '.[test]'
pytest
```

## 数据源说明

生产数据必须经 `backend/app/providers` 中的 Provider 抽象接入。Tushare Token 通过环境变量 `TUSHARE_TOKEN` 注入，不得提交到 Git。当前 API 默认使用确定性 demo 数据，便于无 token 环境验证前后端与计算链路。

## 计算口径

默认 AMV-V1：

```text
market_amount_t = Σ amount_i,t
amv_v1_t = CN_SMA(market_amount_t / 1e8, 10, 1)
amv_v1_pct_t = amv_v1_t / amv_v1_(t-1) - 1
```

4.3% 仅作为可配置事件阈值，不单独构成交易指令。
