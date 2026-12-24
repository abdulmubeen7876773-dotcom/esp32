# Lesson 05 — Button Controls LED with ESP32

Your first input: a push button controls the LED from Lesson 04.

```
Push button: GPIO22 -> button -> GND   (INPUT_PULLUP, pressed = LOW)
LED:         GPIO2 -> 220 ohm resistor -> LED anode (long leg)
             LED cathode (short leg) -> GND
```

Place the button across the breadboard centre gap so its two leg pairs are
not shorted together. Unplug USB before wiring, and never connect 5V to a
GPIO pin — ESP32 logic is 3.3V.

- 📖 Written guide: https://esp32engine.com/guides/button-led-control.html
- ▶️ Video lesson: https://www.youtube.com/watch?v=8qq8yby1Qpk
- 🔌 Pinout tool: https://esp32engine.com/tools/esp32-pinout-tool.html

Assignment: build the circuit, upload the sketch, and prove PRESSED/RELEASED
in Serial Monitor at 115200 baud. Bonus: invert the logic (LED on when
released) or make the LED stay on 3 seconds after a press.
