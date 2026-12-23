# Lesson 04 — Blink an LED (Your First Circuit)

Blink the built-in LED and an external LED wired the safe way:

```
GPIO2 (D2) -> 220 ohm resistor -> LED anode (long leg)
LED cathode (short leg) -> GND
```

Unplug USB before wiring. The resistor is never optional — it limits the LED
current so neither the LED nor the GPIO is damaged.

- 📖 Written guide: https://esp32engine.com/guides/blink-led-esp32.html
- ▶️ Video lesson: https://www.youtube.com/watch?v=Wm_ITyeC5JU
- 🧮 Resistor calculator: https://esp32engine.com/tools/led-resistor-calculator.html

Assignment: try `delay(200)` and `delay(1000)`, then blink SOS
(three short, three long, three short).
