# Lesson 06 — Digital Inputs & Floating Pins

Why an unconnected ESP32 input reads random HIGH/LOW values, and how
INPUT_PULLUP fixes it. Uses the same button as Lesson 05.

```
Push button: GPIO22 -> button -> GND   (INPUT_PULLUP, pressed = LOW)
```

Place the button across the breadboard centre gap so its two leg pairs are
not shorted together. Unplug USB before wiring, and never connect 5V to a
GPIO pin — ESP32 logic is 3.3V. GPIO34–39 are input-only and have no
internal pull resistors, so use an external 10 kΩ resistor there.

- 📖 Written guide: https://esp32engine.com/guides/digital-inputs-floating-pins.html
- ▶️ Video lesson: https://www.youtube.com/watch?v=BgzWPt1XU7Y
- 🔌 Pinout tool: https://esp32engine.com/tools/esp32-pinout-tool.html

Assignment: run the sketch with INPUT_PULLUP and watch the stable readings
in Serial Monitor at 115200 baud. Then change one word to INPUT, re-upload,
leave the button released and watch the pin float (hands near and far) —
then change it back. Bonus: wire an external 10 kΩ pull-down with the
button to 3.3V.
