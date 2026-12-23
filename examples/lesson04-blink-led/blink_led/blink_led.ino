// ESP32 Engine Academy — Lesson 04: Blink an LED with ESP32
// Guide: https://esp32engine.com/guides/blink-led-esp32.html
// Video: https://www.youtube.com/watch?v=Wm_ITyeC5JU
// Wiring: GPIO2 -> 220 ohm resistor -> LED anode (long leg),
//         LED cathode (short leg) -> GND. Unplug USB before wiring.

#include <Arduino.h>

constexpr uint8_t LED_PIN = 2;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
}

void loop() {
  digitalWrite(LED_PIN, HIGH);
  delay(500);
  digitalWrite(LED_PIN, LOW);
  delay(500);
}
