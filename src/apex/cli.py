from datetime import datetime, timedelta, timezone
from apex.data.base import StaticMarketDataProvider
from apex.models import Candle
from apex.risk.guard import RiskGuard, RiskLimits, RiskSnapshot
from apex.strategies.momentum_demo import SimpleMomentumDemo

def main() -> None:
    now = datetime.now(timezone.utc)
    prices = [2300.0, 2301.5, 2302.0, 2304.25]
    candles = [Candle("XAUUSD", now + timedelta(minutes=i), p, p + 0.5, p - 0.5, p + 0.1)
               for i, p in enumerate(prices)]
    provider = StaticMarketDataProvider(candles)
    history = list(provider.get_candles("XAUUSD", limit=20))
    signal = SimpleMomentumDemo().generate_signal(history)
    decision = RiskGuard(RiskLimits()).evaluate(RiskSnapshot(0.0, 0.0, 0))
    print("APEX research demo — no broker connection and no orders are placed.")
    print(f"Example signal: {signal.side.value} {signal.symbol} ({signal.reason})")
    print(f"Risk gate example: {'ALLOW' if decision.allowed else 'BLOCK'}")

if __name__ == "__main__":
    main()
