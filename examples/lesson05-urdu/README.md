# Lesson 05 Urdu — Button Se LED Control

Urdu version of Lesson 05: a push button on GPIO22 with `INPUT_PULLUP`
controls an LED on GPIO2. Pressed reads LOW (active-low) because the
button connects the pin to GND.

```
Button: GPIO22 -> button -> GND, INPUT_PULLUP (released HIGH, pressed LOW)
LED:    GPIO2 -> 220 ohm -> LED anode, cathode -> GND
```

Place the button across the breadboard centre gap. Unplug USB before
wiring, and never connect 5V to a GPIO pin — ESP32 logic is 3.3V.

- ▶️ Urdu video: https://www.youtube.com/watch?v=iSzSX1UYsiQ
- ▶️ English video: https://www.youtube.com/watch?v=8qq8yby1Qpk
- 📖 Written guide: https://esp32engine.com/guides/button-led-control.html
- 🎓 Lesson page: https://esp32engine.com/academy/course-1/lesson-05.html

Assignment: wire the GPIO22 button with INPUT_PULLUP and control the LED,
then comment "Lesson 05 ho gaya ✅" on the Urdu video.
