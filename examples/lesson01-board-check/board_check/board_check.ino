// ESP32 Engine Academy — Lesson 01: What Is ESP32?
// Guide: https://esp32engine.com/guides/what-is-esp32.html
// Video: https://www.youtube.com/watch?v=mLC5LjDf450
// Board: ESP32-WROOM-32 on a 30-pin DevKit V1

#include <Arduino.h>

void setup() {
  Serial.begin(115200);
  delay(200);

  Serial.println("ESP32 Engine Academy - Lesson 01 board check");
  Serial.print("Chip model: ");
  Serial.println(ESP.getChipModel());
  Serial.print("Chip revision: ");
  Serial.println(ESP.getChipRevision());
  Serial.print("CPU cores: ");
  Serial.println(ESP.getChipCores());
  Serial.print("CPU frequency MHz: ");
  Serial.println(ESP.getCpuFreqMHz());
  Serial.print("Flash size bytes: ");
  Serial.println(ESP.getFlashChipSize());
  Serial.print("Free heap bytes: ");
  Serial.println(ESP.getFreeHeap());
  Serial.println("If the chip model says ESP32, your board is ready for Lesson 02.");
}

void loop() {
  delay(1000);
}
