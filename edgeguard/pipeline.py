"""Window processing orchestration."""

from __future__ import annotations

from datetime import datetime, timezone

import numpy as np

from edgeguard.detector import RobustBaselineDetector
from edgeguard.features import extract_features


def process_window(
    samples: np.ndarray,
    sample_rate_hz: float,
    detector: RobustBaselineDetector,
) -> dict[str, object]:
    features = extract_features(samples, sample_rate_hz)
    result = detector.score(features)
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "features": features,
        **result,
    }
