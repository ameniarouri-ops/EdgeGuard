"""Optional JSON-lines serial adapter for a future ESP32 sensor node.

Install the optional dependency with: pip install -e ".[serial]"
"""

from __future__ import annotations

import json
from typing import TextIO

import numpy as np


def parse_window_line(line: str) -> tuple[np.ndarray, float, int | None]:
    """Parse one JSON-lines vibration window.

    Expected keys: samples, sample_rate_hz; timestamp_ms is optional.
    """
    try:
        payload = json.loads(line)
    except json.JSONDecodeError as exc:
        raise ValueError("Serial message is not valid JSON.") from exc
    if not isinstance(payload, dict) or not {"samples", "sample_rate_hz"} <= payload.keys():
        raise ValueError("Serial message must contain samples and sample_rate_hz.")
    samples = np.asarray(payload["samples"], dtype=float).reshape(-1)
    rate = float(payload["sample_rate_hz"])
    if samples.size < 8 or not np.isfinite(samples).all():
        raise ValueError("Serial window must contain at least 8 finite samples.")
    if not np.isfinite(rate) or rate <= 0:
        raise ValueError("sample_rate_hz must be a positive finite number.")
    timestamp = payload.get("timestamp_ms")
    return samples, rate, int(timestamp) if timestamp is not None else None


def iter_serial_windows(port: str, baudrate: int = 115200):
    """Yield parsed windows from a serial port (requires the serial extra)."""
    try:
        import serial
    except ImportError as exc:
        raise RuntimeError('Install serial support with: pip install -e ".[serial]"') from exc

    with serial.Serial(port, baudrate=baudrate, timeout=2) as connection:
        while True:
            raw = connection.readline()
            if not raw:
                continue
            try:
                yield parse_window_line(raw.decode("utf-8").strip())
            except (UnicodeDecodeError, ValueError):
                # Ignore malformed/incomplete lines; callers can add logging if needed.
                continue
