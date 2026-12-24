// ESP32 Engine Academy — Lesson 05: Button Controls LED with ESP32
// Guide: https://esp32engine.com/guides/button-led-control.html
// Video: https://www.youtube.com/watch?v=8qq8yby1Qpk
// Wiring: push button between GPIO22 and GND (INPUT_PULLUP, no external
//         resistor needed — pressed reads LOW), button across the
//         breadboard centre gap. LED: GPIO2 -> 220 ohm resistor ->
//         LED anode (long leg), LED cathode (short leg) -> GND.
//         Unplug USB before wiring. Never connect 5V to a GPIO pin.

#include <Arduino.h>

const int BUTTON_PIN = 22;
const int LED_PIN = 2;

void setup() {
  Serial.begin(115200);
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  Serial.println("Button controls LED mission ready");
}

void loop() {
  int buttonReading = digitalRead(BUTTON_PIN);
  bool buttonPressed = (buttonReading == LOW);

  digitalWrite(LED_PIN, buttonPressed ? HIGH : LOW);

  if (buttonPressed) {
    Serial.println("Button: PRESSED | LED: ON");
  } else {
    Serial.println("Button: RELEASED | LED: OFF");
  }

  delay(100);
}
