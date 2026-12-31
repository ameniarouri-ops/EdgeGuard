"""Interpretable robust-baseline anomaly detector."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

DEFAULT_FEATURES = ("rms", "peak_to_peak", "crest_factor", "kurtosis")


@dataclass
class RobustBaselineDetector:
    """Detect feature deviations using median and median absolute deviation."""

    feature_names: tuple[str, ...] = DEFAULT_FEATURES
    threshold: float = 4.5
    _medians: dict[str, float] | None = None
    _scales: dict[str, float] | None = None

    @property
    def fitted(self) -> bool:
        return self._medians is not None

    def fit(self, rows: list[dict[str, float]]) -> "RobustBaselineDetector":
        if len(rows) < 5:
            raise ValueError("At least five baseline windows are required.")
        medians: dict[str, float] = {}
        scales: dict[str, float] = {}
        for name in self.feature_names:
            values = np.asarray([row[name] for row in rows], dtype=float)
            if not np.isfinite(values).all():
                raise ValueError(f"Baseline feature {name!r} contains non-finite values.")
            median = float(np.median(values))
            mad = float(np.median(np.abs(values - median)))
            medians[name] = median
            scales[name] = max(1.4826 * mad, abs(median) * 0.02, 1e-6)
        self._medians, self._scales = medians, scales
        return self

    def score(self, row: dict[str, float]) -> dict[str, object]:
        if not self.fitted or self._medians is None or self._scales is None:
            raise RuntimeError("Fit the detector on healthy baseline windows first.")
        deviations = {
            name: abs(float(row[name]) - self._medians[name]) / self._scales[name]
            for name in self.feature_names
        }
        score = float(max(deviations.values()))
        flagged = score >= self.threshold
        drivers = sorted(deviations, key=deviations.get, reverse=True)
        reasons = [
            f"{name.replace('_', ' ')} differs from baseline by {deviations[name]:.1f} robust scales"
            for name in drivers[:2]
            if deviations[name] >= self.threshold
        ]
        return {
            "score": score,
            "is_anomaly": flagged,
            "severity": "critical" if score >= self.threshold * 2 else "warning" if flagged else "normal",
            "drivers": drivers[:2],
            "reasons": reasons or ["Feature values remain within the configured baseline threshold."],
        }
