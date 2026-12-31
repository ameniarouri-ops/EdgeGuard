"""Deterministic synthetic vibration windows for development and demos."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class SyntheticVibrationSource:
    sample_rate_hz: float = 1_000.0
    window_seconds: float = 1.0
    seed: int = 7
    _rng: np.random.Generator | None = None
    _index: int = 0

    def __post_init__(self) -> None:
        if self.sample_rate_hz <= 0 or self.window_seconds <= 0:
            raise ValueError("Sample rate and window duration must be positive.")
        self._rng = np.random.default_rng(self.seed)

    def next_window(self, scenario: str = "normal") -> np.ndarray:
        """Return one simulated acceleration window (arbitrary units)."""
        if scenario not in {"normal", "imbalance", "impact"}:
            raise ValueError("scenario must be normal, imbalance, or impact.")
        assert self._rng is not None
        count = int(self.sample_rate_hz * self.window_seconds)
        t = np.arange(count) / self.sample_rate_hz
        amplitude = 0.35 if scenario == "normal" else 1.25 if scenario == "imbalance" else 0.4
        signal = amplitude * np.sin(2 * np.pi * 30 * t)
        signal += 0.08 * np.sin(2 * np.pi * 90 * t)
        signal += self._rng.normal(0.0, 0.035, count)
        if scenario == "impact":
            for location in (0.22, 0.51, 0.79):
                signal += 1.8 * np.exp(-((t - location) / 0.004) ** 2)
        self._index += 1
        return signal.astype(float)

    @property
    def window_index(self) -> int:
        return self._index
