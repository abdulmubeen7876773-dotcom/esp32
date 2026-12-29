// ESP32 Engine Academy - Course 1, Lesson 09
// Multiple Buttons & State Detection
// Board: ESP32-WROOM-32 on 30-pin DevKit V1 (3.3V logic)
// Buttons A/B/C: GPIO22 / GPIO21 / GPIO19 to GND, INPUT_PULLUP
//   released = HIGH, pressed = LOW (active-low)
// LEDs A/B/C: GPIO2 / GPIO4 / GPIO5, each via 220 ohm resistor to LED anode,
//   LED cathode to GND. Each accepted press toggles its LED and counts once.
// Combo: hold A + B together -> one "Combo A+B" event (edge, not repeated).

struct Button {
  uint8_t pin;
  uint8_t ledPin;
  const char* name;
  int lastReading;            // newest raw sample
  int stableState;            // last accepted (debounced) state
  unsigned long lastChangeMs; // when the raw reading last flipped
  unsigned int pressCount;
  bool ledOn;
};

Button buttons[] = {
  {22, 2, "A", HIGH, HIGH, 0, 0, false},
  {21, 4, "B", HIGH, HIGH, 0, 0, false},
  {19, 5, "C", HIGH, HIGH, 0, 0, false},
};
const int BUTTON_COUNT = sizeof(buttons) / sizeof(buttons[0]);
const unsigned long DEBOUNCE_MS = 40;
bool comboWasActive = false;

void updateButton(Button &b) {
  int reading = digitalRead(b.pin);
  if (reading != b.lastReading) {      // raw flip: restart debounce timer
    b.lastChangeMs = millis();
    b.lastReading = reading;
  }
  if (millis() - b.lastChangeMs >= DEBOUNCE_MS
      && reading != b.stableState) {   // quiet long enough: accept it
    b.stableState = reading;
    if (b.stableState == LOW) {        // pressed edge (active-low)
      b.pressCount++;
      b.ledOn = !b.ledOn;
      digitalWrite(b.ledPin, b.ledOn ? HIGH : LOW);
      Serial.print("Button ");
      Serial.print(b.name);
      Serial.print(" pressed, count: ");
      Serial.println(b.pressCount);
    } else {
      Serial.print("Button ");
      Serial.print(b.name);
      Serial.println(" released");
    }
  }
}

void checkCombo() {
  bool combo = (buttons[0].stableState == LOW)
            && (buttons[1].stableState == LOW);
  if (combo && !comboWasActive) {      // combo edge: fire once
    Serial.println("Combo A+B detected");
  }
  comboWasActive = combo;              // remember previous combo state
}

void setup() {
  Serial.begin(115200);
  for (int i = 0; i < BUTTON_COUNT; i++) {
    pinMode(buttons[i].pin, INPUT_PULLUP);
    pinMode(buttons[i].ledPin, OUTPUT);
    digitalWrite(buttons[i].ledPin, LOW);
  }
  Serial.println("Multiple buttons ready");
}

void loop() {
  for (int i = 0; i < BUTTON_COUNT; i++) {
    updateButton(buttons[i]);          // each button keeps its own state
  }
  checkCombo();
}
