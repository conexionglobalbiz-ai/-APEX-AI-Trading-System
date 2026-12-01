from dataclasses import dataclass
from datetime import datetime
from enum import Enum

class Side(str, Enum):
    BUY = "buy"
    SELL = "sell"
    FLAT = "flat"

@dataclass(frozen=True)
class Candle:
    symbol: str
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float = 0.0

    def __post_init__(self) -> None:
        if not self.symbol:
            raise ValueError("symbol must not be empty")
        if min(self.open, self.high, self.low, self.close) <= 0:
            raise ValueError("OHLC prices must be positive")
        if self.high < max(self.open, self.close, self.low):
            raise ValueError("high must be the maximum OHLC value")
        if self.low > min(self.open, self.close, self.high):
            raise ValueError("low must be the minimum OHLC value")
        if self.volume < 0:
            raise ValueError("volume cannot be negative")

@dataclass(frozen=True)
class Signal:
    symbol: str
    side: Side
    reason: str
    strategy_id: str
    timestamp: datetime
