import pytest

from sample_py_pkg.rate_limiter import RateLimiter


# 目標値との差が max_delta 以内なら、1回で目標値に到達すること
def test_small_change_reaches_target():
    limiter = RateLimiter(max_delta=1.0)
    assert limiter.update(0.5) == pytest.approx(0.5)


# 目標値が大きく増えた場合、1回あたり max_delta ずつしか増えないこと
def test_large_increase_is_limited():
    limiter = RateLimiter(max_delta=0.5)
    assert limiter.update(2.0) == pytest.approx(0.5)
    assert limiter.update(2.0) == pytest.approx(1.0)


# 目標値が大きく減った場合も、1回あたり max_delta ずつしか減らないこと
def test_large_decrease_is_limited():
    limiter = RateLimiter(max_delta=0.5, initial=1.0)
    assert limiter.update(-2.0) == pytest.approx(0.5)


# 何回か update すると目標値に到達し、それ以上は行き過ぎないこと
def test_converges_without_overshoot():
    limiter = RateLimiter(max_delta=0.4)
    for _ in range(10):
        limiter.update(1.0)
    assert limiter.value == pytest.approx(1.0)


# reset で出力値が指定した値に戻ること
def test_reset():
    limiter = RateLimiter(max_delta=0.5)
    limiter.update(1.0)
    limiter.reset(0.2)
    assert limiter.value == pytest.approx(0.2)


# max_delta が 0 以下だと ValueError になること
@pytest.mark.parametrize('max_delta', [0.0, -0.1])
def test_non_positive_max_delta_raises(max_delta):
    with pytest.raises(ValueError):
        RateLimiter(max_delta=max_delta)
