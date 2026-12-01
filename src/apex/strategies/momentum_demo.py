from collections.abc import Sequence
from apex.models import Candle, Side, Signal

class SimpleMomentumDemo:
    """Educational signal example only; not a validated trading strategy."""
    strategy_id = "simple-momentum-demo"

    def __init__(self, lookback: int = 3) -> None:
        if lookback < 2:
            raise ValueError("lookback must be at least 2")
        self.lookback = lookback

    def generate_signal(self, candles: Sequence[Candle]) -> Signal:
        if len(candles) < self.lookback:
            raise ValueError("not enough candles")
        first, last = candles[-self.lookback], candles[-1]
        side = Side.BUY if last.close > first.close else (
            Side.SELL if last.close < first.close else Side.FLAT
        )
        return Signal(last.symbol, side,
                      f"Close changed from {first.close:.5f} to {last.close:.5f}",
                      self.strategy_id, last.timestamp)
