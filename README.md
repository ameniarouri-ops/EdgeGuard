# EdgeGuard

[![tests](https://github.com/ameniarouri-ops/EdgeGuard/actions/workflows/tests.yml/badge.svg)](https://github.com/ameniarouri-ops/EdgeGuard/actions/workflows/tests.yml)

**Vibration-based machine condition monitoring with explainable anomaly detection.**

EdgeGuard is a Python-first condition-monitoring prototype designed to show how vibration signals can be collected, transformed into useful features, and screened for unusual machine behaviour. It includes a deterministic signal simulator, an interpretable baseline detector, event history, a dashboard, and an optional serial input path for an ESP32 node.

> **Project status:** software prototype. The default demo uses synthetic vibration data. The ESP32 serial interface is an integration path, not evidence of physical-hardware validation. EdgeGuard detects deviations from a learned baseline; it does not diagnose a specific mechanical fault or estimate remaining useful life.

## Why this project?

Unexpected machine vibration can be an early indication that operating conditions have changed. A small monitoring system can help an operator notice and investigate those changes before they become expensive downtime.

EdgeGuard demonstrates the end-to-end workflow:

1. Generate or ingest vibration windows.
2. Extract time- and frequency-domain signal features.
3. Establish a healthy reference baseline.
4. Flag windows that differ significantly from that baseline.
5. Explain the result with the features that contributed most.
6. Keep a local history of detected events.

## Implemented prototype capabilities

- Reproducible synthetic vibration scenarios (normal operation and injected disturbances).
- Signal features such as RMS, peak-to-peak, crest factor, kurtosis, dominant frequency, and spectral-band energy.
- Robust baseline anomaly scoring with configurable thresholds.
- Severity labels and human-readable detection reasons.
- SQLite event history.
- Streamlit monitoring dashboard.
- Optional newline-delimited JSON serial input for an ESP32-based sensor node.
- Unit tests and continuous integration.

## Quick start

Requirements: Python 3.10 or newer.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

python -m pip install -e ".[dev]"
streamlit run edgeguard/dashboard.py
```

The dashboard starts with simulated data; no sensor is required for the demo.

## Development

```bash
pytest
ruff check .
```

## Repository layout

```text
edgeguard/       signal processing, detection, sources, storage, dashboard
tests/           automated unit tests
firmware/        optional ESP32 reference firmware
docs/            architecture and hardware notes
```

## Hardware path

The intended sensor path is an accelerometer connected to an ESP32. The firmware/reference interface will publish timestamped sample windows as JSON lines over serial. The Python serial adapter can consume that stream. Sensor selection, mounting, sampling rate, calibration, and anti-alias filtering all affect measurement quality and must be validated on the actual machine.

See [the hardware guide](docs/hardware.md) for the current interface and limitations.

## Important limitations

- Synthetic signals are for development and demonstration, not a substitute for measured machine data.
- A vibration anomaly is a reason to inspect a machine, not proof of a particular fault.
- Thresholds and baselines must be calibrated for each machine, sensor position, and operating regime.
- No physical ESP32/accelerometer validation is claimed unless explicitly documented with test evidence.
- This prototype does not provide safety-critical monitoring or remaining-useful-life predictions.

## License

MIT. See [LICENSE](LICENSE).
