# ESP32 Engine

**Learn ESP32 step by step — free guides, an Academy course, browser tools and video lessons.**

🌐 Website: [esp32engine.com](https://esp32engine.com) ·
🎓 Academy: [esp32engine.com/academy.html](https://esp32engine.com/academy.html) ·
📚 Guides: [esp32engine.com/guides.html](https://esp32engine.com/guides.html) ·
🛠️ Tools: [esp32engine.com/tools.html](https://esp32engine.com/tools.html) ·
▶️ YouTube: [@ESP32Engine](https://www.youtube.com/@ESP32Engine) (Academy English) ·
[@ESP32EngineUrdu](https://www.youtube.com/@ESP32EngineUrdu) (Academy Urdu) ·
[@ESP32-ENGINE](https://www.youtube.com/@ESP32-ENGINE) (reference guides)

ESP32 Engine is a beginner-friendly ESP32 learning platform: 46 Academy lessons,
51 projects, written guides with wiring diagrams and code, and free interactive
tools that run in your browser:

- [Interactive ESP32 pinout tool](https://esp32engine.com/tools/esp32-pinout-tool.html) — click any pin of the 30-pin DevKit V1 to see its functions and warnings (strapping, input-only and flash pins clearly marked)
- [ESP32 ADC calculator](https://esp32engine.com/tools/esp32-adc-calculator.html) — raw ADC value ↔ voltage, with attenuation and resolution settings
- [LED resistor calculator](https://esp32engine.com/tools/led-resistor-calculator.html) — standard resistor value, actual current and wattage for your LED
- [PWM calculator](https://esp32engine.com/tools/esp32-pwm-calculator.html) — frequency/duty/resolution with ready Arduino code
- [Voltage divider calculator](https://esp32engine.com/tools/voltage-divider-calculator.html) — make a 5 V sensor safe for a 3.3 V ADC pin
- [Battery life calculator](https://esp32engine.com/tools/battery-life-calculator.html) — deep-sleep duty cycle runtime in hours/days
- [Resistor color code calculator](https://esp32engine.com/tools/resistor-color-code-calculator.html) — 4/5-band decode and reverse encode
- [GPIO planner](https://esp32engine.com/tools/esp32-gpio-planner.html) — assign pins with conflict, strapping and input-only warnings

## Course 1 — ESP32 Fundamentals

Start here if you are new to ESP32. Each lesson has a video, a dedicated
[lesson page](https://esp32engine.com/academy.html) (video, sketch, assignment,
quiz, progress tracking), a written guide and a runnable sketch in
[`examples/`](examples/). Lessons 01–03 are also available in Urdu on
[@ESP32EngineUrdu](https://www.youtube.com/@ESP32EngineUrdu).

| Lesson | Video | Written guide | Sketch |
|--------|-------|---------------|--------|
| [01](https://esp32engine.com/academy/course-1/lesson-01.html) — What Is ESP32? Board Tour & Getting Started | [YouTube](https://www.youtube.com/watch?v=mLC5LjDf450) | [Guide](https://esp32engine.com/guides/what-is-esp32.html) | [examples/lesson01-board-check](examples/lesson01-board-check/) |
| [02](https://esp32engine.com/academy/course-1/lesson-02.html) — ESP32 Pinout Explained | [YouTube](https://www.youtube.com/watch?v=pPxT7mZdNso) | [Guide](https://esp32engine.com/guides/esp32-pinout.html) | [examples/lesson02-safe-pins](examples/lesson02-safe-pins/) |
| [03](https://esp32engine.com/academy/course-1/lesson-03.html) — Add ESP32 to Arduino IDE | [YouTube](https://www.youtube.com/watch?v=-6t_R0Rqs2c) | [Guide](https://esp32engine.com/guides/installing-arduino-ide-esp32.html) | [examples/lesson03-setup-test](examples/lesson03-setup-test/) |
| [04](https://esp32engine.com/academy/course-1/lesson-04.html) — Blink an LED with ESP32 | [YouTube](https://www.youtube.com/watch?v=Wm_ITyeC5JU) | [Guide](https://esp32engine.com/guides/blink-led-esp32.html) | [examples/lesson04-blink-led](examples/lesson04-blink-led/) |
| [05](https://esp32engine.com/academy/course-1/lesson-05.html) — Button Controls LED with ESP32 | [YouTube](https://www.youtube.com/watch?v=8qq8yby1Qpk) | [Guide](https://esp32engine.com/guides/button-led-control.html) | [examples/lesson05-button-led](examples/lesson05-button-led/) |
| [06](https://esp32engine.com/academy/course-1/lesson-06.html) — Digital Inputs & Floating Pins | [YouTube](https://www.youtube.com/watch?v=BgzWPt1XU7Y) | [Guide](https://esp32engine.com/guides/digital-inputs-floating-pins.html) | [examples/lesson06-digital-inputs](examples/lesson06-digital-inputs/) |
| [07](https://esp32engine.com/academy/course-1/lesson-07.html) — Pull-Up vs Pull-Down Resistors | [YouTube](https://www.youtube.com/watch?v=gR8h6l4hJoI) | [Guide](https://esp32engine.com/guides/pull-up-vs-pull-down-resistors.html) | [examples/lesson07-pull-resistors](examples/lesson07-pull-resistors/) |

## Hardware standard

Every lesson uses the same board so beginners are never confused by pin
differences: **ESP32-WROOM-32 on a 30-pin ESP32 DevKit V1** (15 pins per side,
antenna at the top, USB at the bottom, 3.3 V logic). ESP32 GPIO pins are
**not 5 V tolerant** — always check a pin in the
[pinout tool](https://esp32engine.com/tools/esp32-pinout-tool.html) before wiring.

This repository contains the full source of the website (static-first, no
server required at runtime) plus the lesson example sketches.

---

## Quick start

**Edit content** in `content/`, then rebuild:

```bash
build.bat
```

Push to `main` and GitHub Actions rebuilds + deploys automatically.

## Developer Setup

1. Clone the repository.
2. Run `setup.bat`.
3. Run `build.bat`.
4. Done.

---

## Documentation

| Guide | For |
|-------|-----|
| [docs/README.md](docs/README.md) | Documentation map — where every doc type belongs |
| [docs/editorial/MANIFESTO.md](docs/editorial/MANIFESTO.md) | Principles and mission |
| [docs/guides/CONTENT_EDITOR_GUIDE.md](docs/guides/CONTENT_EDITOR_GUIDE.md) | Adding guides, components, projects — no coding needed |
| [docs/engineering/DEVELOPER_ARCHITECTURE.md](docs/engineering/DEVELOPER_ARCHITECTURE.md) | Build pipeline, static architecture, Phase 2 path |
| [content/manifest.yaml](content/manifest.yaml) | Content folder map |
| [static.config.yaml](static.config.yaml) | Phase 1 static-first config |

---

## Architecture (Phase 1)

- **Content:** YAML files in `content/` (version-controlled)
- **Build:** Python scripts in `tools/` (run locally or in CI)
- **Deploy:** Static HTML + JSON on GitHub Pages
- **Search:** Client-side via `search-index.json`
- **No:** database, auth, admin panel, or runtime server

---

## Coming back after a break?

1. Edit YAML in `content/`
2. Run `build.bat`
3. Push to `main`

See [docs/guides/CONTENT_EDITOR_GUIDE.md](docs/guides/CONTENT_EDITOR_GUIDE.md) for step-by-step instructions.
