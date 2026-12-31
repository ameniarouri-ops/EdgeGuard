# Roadmap

## Current prototype
- [x] Deterministic synthetic vibration windows
- [x] Time- and frequency-domain feature extraction
- [x] Robust healthy-baseline anomaly scoring
- [x] SQLite event history
- [x] Streamlit demo dashboard
- [x] JSON-lines serial message parser
- [x] Automated tests and CI workflow

## Next validation steps
- [ ] Connect a selected accelerometer to an ESP32 and validate the electrical interface.
- [ ] Implement and test firmware sampling, calibration, and serial framing on the target board.
- [ ] Record labelled data from a controlled test rig.
- [ ] Evaluate false-positive and false-negative rates across operating speeds and loads.
- [ ] Add machine-specific baselines and operator-reviewed event annotations.

The checked items describe repository implementation. The unchecked items require additional hardware, measured data, or evaluation.
