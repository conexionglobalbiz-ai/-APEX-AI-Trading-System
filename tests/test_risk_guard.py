import pytest
from apex.risk.guard import RiskGuard, RiskLimits, RiskSnapshot

def test_allows_snapshot_inside_limits():
    result = RiskGuard(RiskLimits()).evaluate(RiskSnapshot(0.2, 1.0, 0))
    assert result.allowed and result.reasons == ()

def test_blocks_at_daily_loss_limit():
    result = RiskGuard(RiskLimits()).evaluate(RiskSnapshot(1.0, 0.0, 0))
    assert not result.allowed and "Daily loss limit reached" in result.reasons

def test_blocks_at_drawdown_limit():
    result = RiskGuard(RiskLimits()).evaluate(RiskSnapshot(0.0, 5.0, 0))
    assert not result.allowed

def test_blocks_at_position_limit():
    result = RiskGuard(RiskLimits()).evaluate(RiskSnapshot(0.0, 0.0, 1))
    assert not result.allowed

def test_rejects_invalid_limits():
    with pytest.raises(ValueError):
        RiskLimits(max_daily_loss_pct=0)
