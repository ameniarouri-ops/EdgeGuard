# ESP32 reference firmware

The `esp32_analog_vibration` sketch demonstrates the proposed serial contract using an analog accelerometer output connected to ADC1 GPIO34.

## Assumptions

- ESP32 development board with Arduino core.
- Analog accelerometer output compatible with the ESP32 ADC input voltage range.
- Sensor output connected to GPIO34 and a shared ground.
- Serial monitor/host configured for 115200 baud.

The sketch emits one JSON line containing 1,000 raw ADC samples at a nominal 1 kHz. The values are **raw ADC counts**, not calibrated acceleration. The sampling loop is a simple reference implementation; timing jitter, ADC behaviour, analog bandwidth, and serial throughput must be measured on the target board.

## Safety and validation

Do not connect a sensor output that can exceed the ESP32 input voltage limits. Verify the exact board and sensor datasheets before wiring. This firmware has not been physically tested in this repository. It is not suitable for safety-critical monitoring.
