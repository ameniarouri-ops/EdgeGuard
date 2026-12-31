import pytest

from edgeguard.detector import RobustBaselineDetector


def test_detector_flags_large_rms_deviation():
    rows = [
        {"rms": 1.0 + i * 0.001, "peak_to_peak": 2.0, "crest_factor": 1.4, "kurtosis": 3.0}
        for i in range(20)
    ]
    detector = RobustBaselineDetector().fit(rows)
    result = detector.score(
        {"rms": 3.0, "peak_to_peak": 2.0, "crest_factor": 1.4, "kurtosis": 3.0}
    )
    assert result["is_anomaly"] is True
    assert result["severity"] in {"warning", "critical"}
    assert result["drivers"][0] == "rms"


def test_requires_sufficient_baseline():
    with pytest.raises(ValueError):
        RobustBaselineDetector().fit([{"rms": 1.0}])
