# APEX AI Trading System

A modular, research-first framework combining Python market intelligence with a planned MetaTrader 5 (MQL5) execution layer.

> **Status: Foundation / research-only.** This is not a production-ready trading system, does not promise profitability, and currently places no broker orders. Trading is risky and losses can exceed deposits when leverage is used.

## Principles
- Research and paper trading before live execution.
- Human approval for strategy changes and live activation.
- Risk controls independent of strategy signals.
- Reproducible tests, configuration, and auditability.
- No claims or guarantees of profitability.

## Foundation
- Typed candle and signal models.
- Deterministic static market-data provider.
- Educational momentum signal example.
- Fail-closed pre-trade risk gate.
- Safe YAML configuration defaults.
- Unit tests and GitHub Actions CI.
- MQL5 integration boundary; no live Expert Advisor yet.

## Quick start
Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
apex-demo
```

The demo uses generated sample candles. It does not connect to a broker or place orders.

## Safe defaults
- Paper mode only; live trading disabled.
- Manual approval required for strategy changes.
- One maximum open position in the example configuration.
- Conservative illustrative loss and drawdown thresholds.

These are software defaults, not trading recommendations or guaranteed loss limits.

## Roadmap
1. Historical data ingestion and validation.
2. Realistic backtesting with spread, commissions, and slippage.
3. Strategy research and ML evaluation with leakage prevention.
4. MT5 demo bridge with explicit operator controls.
5. Monitoring, audit logs, fault handling, and staged releases.

## Security
Never commit passwords, API keys, broker credentials, account numbers, personal information, or proprietary market data. Keep local secrets out of source control.

## License
MIT. See [LICENSE](LICENSE).
