// ESP32 Engine Academy — Lesson 02: ESP32 Pinout Explained
// Guide: https://esp32engine.com/guides/esp32-pinout.html
// Pinout tool: https://esp32engine.com/tools/esp32-pinout-tool.html
// Video: https://www.youtube.com/watch?v=pPxT7mZdNso
// Board: ESP32-WROOM-32 on a 30-pin DevKit V1 (3.3 V logic, NOT 5 V tolerant)

#include <Arduino.h>

constexpr uint8_t LED_PIN = 2;  // Built-in LED on most 30-pin DevKit V1 boards

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  Serial.println("ESP32 pin safety reminders:");
  Serial.println("- GPIO6-GPIO11: never use, connected to the flash chip.");
  Serial.println("- GPIO0, 2, 5, 12, 15: strapping pins, careful at boot.");
  Serial.println("- GPIO34, 35, 36, 39: input only, no internal pull-ups.");
  Serial.println("- GPIO pins are 3.3 V only. Never connect 5 V to a GPIO.");
}

void loop() {
  digitalWrite(LED_PIN, HIGH);
  delay(500);
  digitalWrite(LED_PIN, LOW);
  delay(500);
}
