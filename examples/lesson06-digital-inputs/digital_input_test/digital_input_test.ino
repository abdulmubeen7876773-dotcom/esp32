// ESP32 Engine Academy — Lesson 06: Digital Inputs & Floating Pins
// Guide: https://esp32engine.com/guides/digital-inputs-floating-pins.html
// Video: https://www.youtube.com/watch?v=BgzWPt1XU7Y
// Wiring: push button between GPIO22 and GND (same button as Lesson 05),
//         button across the breadboard centre gap. INPUT_PULLUP gives the
//         released pin a defined HIGH; pressed reads LOW.
//         Floating experiment: change INPUT_PULLUP to INPUT, re-upload,
//         leave the button released and watch the random readings in
//         Serial Monitor — then change it back and watch them go stable.
//         Unplug USB before wiring. Never connect 5V to a GPIO pin.
//         GPIO34-39 have no internal pull resistors; use an external
//         10 kΩ resistor there.

#include <Arduino.h>

const int INPUT_PIN = 22;
int lastState = -1;

void setup() {
  Serial.begin(115200);
  pinMode(INPUT_PIN, INPUT_PULLUP);
  Serial.println("Digital input ready");
}

void loop() {
  int state = digitalRead(INPUT_PIN);
  if (state != lastState) {
    Serial.print("GPIO22 = ");
    Serial.println(state == HIGH ? "HIGH (released)" : "LOW (pressed)");
    lastState = state;
  }
  delay(50);
}
