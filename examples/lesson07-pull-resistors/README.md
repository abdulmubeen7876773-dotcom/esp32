# Lesson 07 — Pull-Up vs Pull-Down Resistors

Why a pressed button reads LOW with a pull-up, and when to choose
pull-down instead. Same GPIO22 button as Lessons 05–06, wired both ways
with an external 10 kΩ resistor.

```
Pull-up:   10 kΩ GPIO22 -> 3.3V,  button GPIO22 -> GND   (released HIGH, pressed LOW)
Pull-down: 10 kΩ GPIO22 -> GND,   button GPIO22 -> 3.3V  (released LOW, pressed HIGH)
```

Build one at a time. Place the button across the breadboard centre gap so
its two leg pairs are not shorted together. Unplug USB before wiring, and
never connect 5V to a GPIO pin — ESP32 logic is 3.3V. The sketch uses
plain `INPUT` because the external resistor does the pulling; never enable
an internal pull at the same time. Always trace the pressed path: current
must pass through the pull resistor (3.3 V ÷ 10 kΩ = 0.33 mA), never a
direct 3.3V-to-GND short. GPIO34–39 have no internal pull resistors, so an
external resistor is required there.

- 📖 Written guide: https://esp32engine.com/guides/pull-up-vs-pull-down-resistors.html
- ▶️ Video lesson: https://www.youtube.com/watch?v=gR8h6l4hJoI
- 🔌 Pinout tool: https://esp32engine.com/tools/esp32-pinout-tool.html

Assignment: build pull-up first and write your prediction before powering
(released HIGH, pressed LOW), then rebuild as pull-down, flip
`PRESSED_IS_LOW` to `false`, predict again, and prove both in Serial
Monitor at 115200 baud.
