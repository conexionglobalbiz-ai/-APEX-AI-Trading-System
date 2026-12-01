from collections.abc import Iterable, Iterator
from typing import Protocol
from apex.models import Candle

class MarketDataProvider(Protocol):
    def get_candles(self, symbol: str, limit: int) -> Iterable[Candle]:
        """Return candles in chronological order."""

class StaticMarketDataProvider:
    """Deterministic provider for local development and tests."""
    def __init__(self, candles: Iterable[Candle]) -> None:
        self._candles = tuple(candles)

    def get_candles(self, symbol: str, limit: int) -> Iterator[Candle]:
        if limit <= 0:
            raise ValueError("limit must be positive")
        matching = [c for c in self._candles if c.symbol == symbol]
        yield from matching[-limit:]
