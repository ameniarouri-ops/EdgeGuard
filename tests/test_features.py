import numpy as np
import pytest

from edgeguard.features import extract_features


def test_extract_features_for_sine_wave():
    sample_rate = 1_000
    t = np.arange(sample_rate) / sample_rate
    features = extract_features(np.sin(2 * np.pi * 50 * t), sample_rate)
    assert features["rms"] == pytest.approx(2**-0.5, rel=0.02)
    assert features["dominant_frequency_hz"] == pytest.approx(50)


def test_rejects_short_or_invalid_input():
    with pytest.raises(ValueError):
        extract_features(np.ones(4), 100)
    with pytest.raises(ValueError):
        extract_features(np.array([1, 2, np.nan, 4, 5, 6, 7, 8]), 100)
