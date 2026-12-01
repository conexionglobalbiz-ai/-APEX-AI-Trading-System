# Architecture

The current foundation separates:
- `data`: market-data provider contract and deterministic static provider.
- `models`: immutable candle and signal structures.
- `strategies`: educational signal generation with no order-placement capability.
- `risk`: independent fail-closed risk decision gate.

Planned stages: validated historical data, realistic backtesting, versioned strategy research, human-approved promotion, MT5 demo bridge, monitoring and emergency shutdown.

Reliability testing must cover stale data, disconnects, rejected orders, partial fills, clock drift, duplicate orders, broker/local state reconciliation, and shutdown behavior.
