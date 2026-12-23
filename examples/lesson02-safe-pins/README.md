# Lesson 02 — Safe Pins Reminder

Blinks the built-in LED on GPIO2 while printing the pin-safety rules from the
pinout lesson: never use GPIO6–GPIO11 (connected to flash), treat strapping
pins (GPIO0, 2, 5, 12, 15) with care at boot, and remember GPIO34/35/36/39
are input-only.

- 📖 Written guide: https://esp32engine.com/guides/esp32-pinout.html
- 🛠️ Interactive pinout tool: https://esp32engine.com/tools/esp32-pinout-tool.html
- ▶️ Video lesson: https://www.youtube.com/watch?v=pPxT7mZdNso

Upload `safe_pins.ino`, open Serial Monitor at **115200 baud**.
