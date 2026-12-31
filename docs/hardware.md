# Hardware integration notes

## Intended prototype

- ESP32 development board
- Accelerometer module with a documented output range and bandwidth
- Secure mechanical mounting to the monitored test rig
- USB serial connection to the host running EdgeGuard

The current Python core and dashboard are usable without hardware. A serial source is planned as an adapter; the wire format below is the proposed contract, not a claim that a board has been tested.

## Proposed serial message

One JSON object per line:

```json
{"timestamp_ms":123456,"sample_rate_hz":1000,"samples":[0.01,-0.02,0.03]}
```

Each message should contain one complete, uniformly sampled window. Validate message length, sampling interval, sensor range, and dropped-window behaviour before using physical data.

## Measurement cautions

- Choose a sample rate based on the frequency range of interest and apply appropriate anti-alias filtering.
- Secure sensor mounting matters; loose mounting can dominate the signal.
- Calibrate sensor offset and scale, and record units.
- Establish a healthy baseline for each machine and operating speed/load.
- Do not use this prototype as a safety interlock or as the sole basis for maintenance decisions.
