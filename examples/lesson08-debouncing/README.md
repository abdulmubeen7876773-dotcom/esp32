# Lesson 08 — Button Debouncing

One press counts once. The metal contacts inside a button bounce for a
few milliseconds on every press and release, so a fast ESP32 counts one
press many times. This sketch uses a non-blocking `millis()` state
machine — `lastReading`, `stableState`, `lastChangeTime` — and accepts
a new state only after 40 ms of quiet. Same GPIO22 button as
Lessons 05–07.

```
Button: GPIO22 -> button -> GND, INPUT_PULLUP  (released HIGH, pressed LOW)
LED:    GPIO2 -> 220 ohm -> LED anode, cathode -> GND
```

Place the button across the breadboard centre gap so its two leg pairs
are not shorted together. Unplug USB before wiring, and never connect
5V to a GPIO pin — ESP32 logic is 3.3V. Debouncing with `delay()`
freezes the whole program; the `millis()` version keeps the loop free.

- 📖 Written guide: https://esp32engine.com/guides/debouncing-buttons.html
- ▶️ Video lesson: https://www.youtube.com/watch?v=zlXZtJtY0hw
- 🎓 Lesson page: https://esp32engine.com/academy/course-1/lesson-08.html

Assignment: first print every raw transition with no debounce and count
the flips from one press. Then run `button_debounce.ino`, confirm
10 presses = count 10 in Serial Monitor at 115200 baud, and test
`DEBOUNCE_MS` at 10, 30, 50 and 120 ms to find the smallest value that
never double-counts.
