// ESP32 Engine Academy — Lesson 07: Pull-Up vs Pull-Down Resistors
// Guide: https://esp32engine.com/guides/pull-up-vs-pull-down-resistors.html
// Video: https://www.youtube.com/watch?v=gR8h6l4hJoI
// Wiring (build ONE at a time, unplug USB before wiring):
//   Pull-up:   10 kΩ from GPIO22 to 3.3V, button from GPIO22 to GND.
//              Released = HIGH, pressed = LOW (active-low).
//   Pull-down: 10 kΩ from GPIO22 to GND, button from GPIO22 to 3.3V.
//              Released = LOW, pressed = HIGH. Set PRESSED_IS_LOW = false.
// Plain INPUT on purpose — the external 10 kΩ resistor does the pulling,
// so never enable an internal pull at the same time. Current while pressed
// is only 3.3 V / 10 kΩ = 0.33 mA. Always trace the pressed path: current
// must pass through the pull resistor, never a direct 3.3V-to-GND short.
// Never connect 5V to a GPIO pin. GPIO34-39 have no internal pull
// resistors; an external resistor like this one is required there.

#include <Arduino.h>

const int INPUT_PIN = 22;
const bool PRESSED_IS_LOW = true;  // pull-up build
int lastState = -1;

void setup() {
  Serial.begin(115200);
  pinMode(INPUT_PIN, INPUT);  // external 10k does the pulling
  Serial.println("Pull resistor test ready");
}

void loop() {
  int state = digitalRead(INPUT_PIN);
  if (state != lastState) {
    bool pressed = PRESSED_IS_LOW ? (state == LOW) : (state == HIGH);
    Serial.println(pressed ? "PRESSED" : "RELEASED");
    lastState = state;
  }
  delay(50);
}
