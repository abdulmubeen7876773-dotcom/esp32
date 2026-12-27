// ESP32 Engine Academy — Lesson 08: Button Debouncing
// Guide: https://esp32engine.com/guides/debouncing-buttons.html
// Video: https://www.youtube.com/watch?v=zlXZtJtY0hw
// Wiring (unplug USB before wiring):
//   Button: GPIO22 -> button -> GND, INPUT_PULLUP
//           (released = HIGH, pressed = LOW)
//   LED:    GPIO2 -> 220 ohm resistor -> LED anode, cathode -> GND
// Contact bounce flips the reading for a few milliseconds on every
// press and release. This sketch accepts a new state only after
// DEBOUNCE_MS of quiet, without ever blocking the loop with delay().
// Never connect 5V to a GPIO pin — ESP32 logic is 3.3V.

#include <Arduino.h>

const int BUTTON_PIN = 22;
const int LED_PIN = 2;
const unsigned long DEBOUNCE_MS = 40;

int lastReading = HIGH;
int stableState = HIGH;
unsigned long lastChangeTime = 0;
int pressCount = 0;
bool ledOn = false;

void setup() {
  Serial.begin(115200);
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  Serial.println("Debounce ready");
}

void loop() {
  int reading = digitalRead(BUTTON_PIN);
  if (reading != lastReading) {
    lastChangeTime = millis();
    lastReading = reading;
  }
  if (millis() - lastChangeTime >= DEBOUNCE_MS && reading != stableState) {
    stableState = reading;
    if (stableState == LOW) {
      pressCount++;
      ledOn = !ledOn;
      digitalWrite(LED_PIN, ledOn ? HIGH : LOW);
      Serial.print("Press count: ");
      Serial.println(pressCount);
    } else {
      Serial.println("Released");
    }
  }
}
