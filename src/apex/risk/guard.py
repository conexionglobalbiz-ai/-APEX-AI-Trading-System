from dataclasses import dataclass

@dataclass(frozen=True)
class RiskLimits:
    max_daily_loss_pct: float = 1.0
    max_drawdown_pct: float = 5.0
    max_positions: int = 1

    def __post_init__(self) -> None:
        if not 0 < self.max_daily_loss_pct <= 100:
            raise ValueError("max_daily_loss_pct must be in (0, 100]")
        if not 0 < self.max_drawdown_pct <= 100:
            raise ValueError("max_drawdown_pct must be in (0, 100]")
        if self.max_positions < 1:
            raise ValueError("max_positions must be at least 1")

@dataclass(frozen=True)
class RiskSnapshot:
    daily_loss_pct: float
    drawdown_pct: float
    open_positions: int

@dataclass(frozen=True)
class RiskDecision:
    allowed: bool
    reasons: tuple[str, ...]

class RiskGuard:
    """Fail-closed pre-trade gate; not a substitute for broker-side protections."""
    def __init__(self, limits: RiskLimits) -> None:
        self.limits = limits

    def evaluate(self, snapshot: RiskSnapshot) -> RiskDecision:
        if snapshot.daily_loss_pct < 0 or snapshot.drawdown_pct < 0 or snapshot.open_positions < 0:
            return RiskDecision(False, ("Invalid risk snapshot; trading blocked",))
        reasons = []
        if snapshot.daily_loss_pct >= self.limits.max_daily_loss_pct:
            reasons.append("Daily loss limit reached")
        if snapshot.drawdown_pct >= self.limits.max_drawdown_pct:
            reasons.append("Maximum drawdown limit reached")
        if snapshot.open_positions >= self.limits.max_positions:
            reasons.append("Maximum open positions reached")
        return RiskDecision(not reasons, tuple(reasons))
