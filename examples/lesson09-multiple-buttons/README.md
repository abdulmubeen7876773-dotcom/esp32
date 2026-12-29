# Lesson 09 — Multiple Buttons & State Detection

Three buttons, three LEDs, one sketch. Each button keeps its own pins,
debounce state and press count inside a `struct`, stored in an array, so
one debounced `updateButton()` handles all of them. Holding A+B together
fires one combo event (edge, not repeated while held).

```
Buttons A/B/C: GPIO22 / GPIO21 / GPIO19 -> button -> GND, INPUT_PULLUP
               (released HIGH, pressed LOW)
LEDs A/B/C:    GPIO2 / GPIO4 / GPIO5 -> 220 ohm -> LED anode, cathode -> GND
```

Place each button across the breadboard centre gap. Unplug USB before
wiring, and never connect 5V to a GPIO pin — ESP32 logic is 3.3V.
Adding a fourth button is one extra line in the `buttons` array.

- 📖 Written guide: https://esp32engine.com/guides/multiple-buttons-state-detection.html
- ▶️ Video lesson: https://www.youtube.com/watch?v=-JzVe5wJ2sk
- 🎓 Lesson page: https://esp32engine.com/academy/course-1/lesson-09.html

Assignment: press each button 5 times and confirm each count reaches 5
independently while each LED toggles. Hold A+B and confirm the combo
prints exactly once in Serial Monitor at 115200 baud.
