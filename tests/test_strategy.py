from datetime import datetime, timezone
from apex.models import Candle, Side
from apex.strategies.momentum_demo import SimpleMomentumDemo

def test_momentum_demo_detects_positive_change():
    candles = [Candle("EURUSD", datetime(2025, 1, i, tzinfo=timezone.utc),
                      1.0, 1.1, 0.9, close)
               for i, close in enumerate((1.01, 1.02, 1.04), start=1)]
    signal = SimpleMomentumDemo(lookback=3).generate_signal(candles)
    assert signal.side == Side.BUY
