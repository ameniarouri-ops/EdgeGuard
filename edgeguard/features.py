"""Vibration signal feature extraction."""

from __future__ import annotations

from itertools import pairwise

import numpy as np
from scipy.stats import kurtosis


def extract_features(samples: np.ndarray, sample_rate_hz: float) -> dict[str, float]:
    """Calculate descriptive time- and frequency-domain features for one window."""
    signal = np.asarray(samples, dtype=float).reshape(-1)
    if signal.size < 8:
        raise ValueError("A vibration window must contain at least 8 samples.")
    if not np.isfinite(signal).all():
        raise ValueError("Samples must all be finite.")
    if sample_rate_hz <= 0:
        raise ValueError("sample_rate_hz must be positive.")

    centered = signal - float(np.mean(signal))
    rms = float(np.sqrt(np.mean(centered**2)))
    peak = float(np.max(np.abs(centered)))
    peak_to_peak = float(np.ptp(signal))
    crest = peak / rms if rms > 1e-12 else 0.0
    kurt = float(kurtosis(centered, fisher=False, bias=False)) if rms > 1e-12 else 0.0

    spectrum = np.abs(np.fft.rfft(centered))
    frequencies = np.fft.rfftfreq(signal.size, d=1.0 / sample_rate_hz)
    if spectrum.size:
        spectrum[0] = 0.0
    dominant = float(frequencies[int(np.argmax(spectrum))]) if np.any(spectrum) else 0.0
    power = spectrum**2
    total = float(np.sum(power))
    band_edges = (0.0, 50.0, 150.0, 500.0, sample_rate_hz / 2.0)
    features = {
        "mean": float(np.mean(signal)),
        "rms": rms,
        "peak": peak,
        "peak_to_peak": peak_to_peak,
        "crest_factor": float(crest),
        "kurtosis": kurt,
        "dominant_frequency_hz": dominant,
    }
    for index, (low, high) in enumerate(pairwise(band_edges), start=1):
        mask = (frequencies >= low) & (frequencies < high)
        features[f"band_{index}_energy"] = float(np.sum(power[mask]) / total) if total else 0.0
    return features
