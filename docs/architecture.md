# Architecture

EdgeGuard separates signal acquisition, signal interpretation, anomaly scoring, and event history.

```text
Synthetic source / ESP32 serial stream
                |
          sample window
                |
       feature extraction
                |
      robust baseline model
                |
    status + score + reasons
                |
          SQLite history
                |
        Streamlit dashboard
```

## Design choices

- **Window-based processing:** each fixed-length sample array is analysed independently.
- **Explicit features:** time-domain amplitude and impulsiveness measures are paired with frequency-domain descriptors.
- **Robust baseline:** the detector uses the median and median absolute deviation rather than assuming normally distributed feature values.
- **Human-readable output:** the result includes the strongest feature deviations and a severity label.
- **Local persistence:** SQLite keeps the prototype simple to run without external infrastructure.

The current dashboard uses generated samples. A real sensor source must preserve sample rate, units, timestamps, and calibration metadata for meaningful interpretation.
