// ESP32 Engine Academy — Lesson 03: Add ESP32 to Arduino IDE
// Guide: https://esp32engine.com/guides/installing-arduino-ide-esp32.html
// Video: https://www.youtube.com/watch?v=-6t_R0Rqs2c
// Board: ESP32 Dev Module (ESP32-WROOM-32, 30-pin DevKit V1)

#include <Arduino.h>

constexpr uint8_t LED_PIN = 2;  // Built-in LED

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  Serial.println("ESP32 Engine Academy - setup test OK");
}

void loop() {
  digitalWrite(LED_PIN, HIGH);
  Serial.println("LED ON");
  delay(500);
  digitalWrite(LED_PIN, LOW);
  Serial.println("LED OFF");
  delay(500);
}
