# Signal processing

For each window, EdgeGuard removes the mean before calculating vibration amplitude and spectrum descriptors.

| Feature | What it describes |
|---|---|
| RMS | Overall signal energy / vibration level |
| Peak | Largest absolute deviation from the mean |
| Peak-to-peak | Full signal range |
| Crest factor | Peak divided by RMS; sensitive to sharp transients |
| Kurtosis | Distribution tail/impulsiveness descriptor |
| Dominant frequency | Frequency bin with greatest FFT magnitude |
| Band energy | Fraction of spectral energy in a broad frequency band |

These are screening features, not fault signatures by themselves. Interpretation depends on machine type, rotational speed, sensor placement, load, and sampling configuration.
