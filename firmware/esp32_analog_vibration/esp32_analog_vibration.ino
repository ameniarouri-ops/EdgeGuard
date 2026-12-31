/*
 * EdgeGuard ESP32 analog accelerometer reference node.
 *
 * Hardware assumption: an analog accelerometer output connected to ESP32 ADC1 GPIO34.
 * GPIO34 is input-only. Power the sensor from a compatible supply and ensure its
 * output never exceeds the ESP32 ADC input range.
 *
 * This sketch is a reference implementation and has not been validated on physical
 * hardware as part of this repository. Output values are raw ADC counts, not calibrated
 * acceleration units.
 */

#include <Arduino.h>

constexpr uint8_t SENSOR_PIN = 34;
constexpr uint32_t SAMPLE_RATE_HZ = 1000;
constexpr uint16_t WINDOW_SAMPLES = 1000;
constexpr uint32_t SAMPLE_PERIOD_US = 1000000UL / SAMPLE_RATE_HZ;

uint16_t samples[WINDOW_SAMPLES];

void setup() {
  Serial.begin(115200);
  analogReadResolution(12);
  analogSetPinAttenuation(SENSOR_PIN, ADC_11db);
  delay(500);
}

void loop() {
  const uint32_t windowStart = millis();
  uint32_t nextSample = micros();

  for (uint16_t i = 0; i < WINDOW_SAMPLES; ++i) {
    while ((int32_t)(micros() - nextSample) < 0) {
      // Wait for the next sampling instant.
    }
    samples[i] = analogRead(SENSOR_PIN);
    nextSample += SAMPLE_PERIOD_US;
  }

  Serial.print("{\"timestamp_ms\":");
  Serial.print(windowStart);
  Serial.print(",\"sample_rate_hz\":");
  Serial.print(SAMPLE_RATE_HZ);
  Serial.print(",\"samples\":[");
  for (uint16_t i = 0; i < WINDOW_SAMPLES; ++i) {
    if (i > 0) Serial.print(',');
    Serial.print(samples[i]);
  }
  Serial.println("]}");
}
