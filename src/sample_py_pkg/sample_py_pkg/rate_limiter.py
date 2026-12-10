"""ROSに依存しないロジック部分(単体テストしやすくするため分離)."""


class RateLimiter:
    """1回の update で出力が変化できる量を max_delta 以下に制限する(速度指令の急変防止用)."""

    def __init__(self, max_delta: float, initial: float = 0.0):
        if max_delta <= 0.0:
            raise ValueError(f'max_delta ({max_delta}) must be > 0')
        self._max_delta = max_delta
        self._value = initial

    @property
    def value(self) -> float:
        """現在の出力値."""
        return self._value

    def update(self, target: float) -> float:
        """target に向けて最大 max_delta だけ出力を近づけ、新しい出力値を返す."""
        delta = target - self._value
        delta = max(-self._max_delta, min(delta, self._max_delta))
        self._value += delta
        return self._value

    def reset(self, value: float = 0.0) -> None:
        """出力値を value にリセットする."""
        self._value = value
