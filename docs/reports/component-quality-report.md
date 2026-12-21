# Component Quality Report

Generated: 2026-12-21T18:40:45Z

Benchmark: **BME280** is the golden standard (`content/components/bme280.yaml`).

Standard: [GOLDEN_COMPONENT_STANDARD.md](../editorial/GOLDEN_COMPONENT_STANDARD.md)

Run `py tools/validate_component_quality.py` to refresh this report.

## Golden Benchmark (BME280)

- Overall: 74/100
- Child: 75 · Parent: 50 · Teacher: 70
- Engineering: 100 · SEO: 65 · Accessibility: 85

## Summary

| Component | Overall | Priority | Missing required |
|-----------|---------|----------|------------------|
| 13.56 MHz RFID Key Fob: Reader Compatibility | 39/100 | HIGH | 9 |
| DC Brushless Fan: Separate Power and Safe Setup | 39/100 | HIGH | 9 |
| Mini DC Gear Motor: Power and First Rotation | 39/100 | HIGH | 9 |
| pH 4 Buffer: Acidic Calibration Point | 39/100 | HIGH | 9 |
| pH 7 Buffer: Neutral Reference and Offset | 39/100 | HIGH | 9 |
| 3.5 mm Audio Jack: Map TRS Contacts | 40/100 | HIGH | 9 |
| USB-A to USB-C Cable: Power Is Not Data | 40/100 | HIGH | 9 |
| Dupont Jumper Wires: Check Connections Before Power | 41/100 | HIGH | 9 |
| Electrolytic Capacitors: Polarity and Low-Voltage Power Support | 41/100 | HIGH | 9 |
| Active Buzzer Module: Safe ESP32 On/Off Control | 43/100 | HIGH | 8 |
| microSD SPI Module: Read a File Safely | 43/100 | HIGH | 8 |
| MPU6050 Motion Sensor: ESP32 Acceleration and Gyroscope | 43/100 | HIGH | 8 |
| TSOP38238 IR Receiver: Decode a Remote with ESP32 | 43/100 | HIGH | 8 |
| VEML6075 UV Sensor: UVA, UVB and Estimated UV Index | 43/100 | HIGH | 8 |
| FT232R Serial Adapter: ESP32 UART Diagnostics | 45/100 | HIGH | 8 |
| MQ-135: Protected ESP32 Analog Readings | 45/100 | HIGH | 8 |
| MQ-2: Protected ESP32 Analog Readings | 45/100 | HIGH | 8 |
| NEO-6M GPS: Read UART Sentences Before Parsing | 45/100 | HIGH | 8 |
| WS2812B RGB Strip: One-Pixel ESP32 Test | 47/100 | HIGH | 7 |
| 2N2222 NPN Transistor: Switch a Small LED with ESP32 | 48/100 | HIGH | 7 |
| MFRC522 RFID Reader: Read a Tag UID with ESP32 | 48/100 | HIGH | 7 |
| A4988 Stepper Driver: Current Limit and First Steps | 49/100 | HIGH | 8 |
| APDS-9960 Sensor: ESP32 RGB, Light and Gesture Inputs | 49/100 | HIGH | 7 |
| L298N Motor Driver: Power, Enable and Safe Direction Test | 50/100 | MEDIUM | 7 |
| Passive Buzzer: Piezo Assumptions and ESP32 Tones | 50/100 | MEDIUM | 7 |
| Four-Lead RGB LED: Common Terminal and ESP32 Color Test | 50/100 | MEDIUM | 7 |
| IRLB8721 MOSFET: Buffered ESP32 Load Switching | 51/100 | MEDIUM | 7 |
| Solderless Breadboard: Connections and First LED Circuit | 51/100 | MEDIUM | 7 |
| SW-420: Observe Digital Vibration Events | 51/100 | MEDIUM | 7 |
| MAX7219 LED Matrix: Power, Wiring and First Pattern | 54/100 | MEDIUM | 6 |
| Reed Switch: ESP32 Magnetic Input and Debouncing | 54/100 | MEDIUM | 6 |
| Analog Joystick: ESP32 Wiring and Axis Readings | 56/100 | MEDIUM | 6 |
| Discrete LEDs: Polarity, Resistors and ESP32 Blink | 56/100 | MEDIUM | 6 |
| Through-Hole Resistors: Values and ESP32 LED Wiring | 56/100 | MEDIUM | 6 |
| SG90 Micro Servo: External Power and ESP32 Pulses | 57/100 | MEDIUM | 6 |
| Tactile Button: Terminal Pairing and ESP32 Input | 58/100 | MEDIUM | 6 |
| ESP32 DevKit: First Use, Power and GPIO Guide | 65/100 | MEDIUM | 6 |
| 1-Channel Relay Module | 66/100 | MEDIUM | 5 |
| BME280 ESP32 Sensor Wiring and Code | 74/100 | MEDIUM | 4 |
| ESP32-CAM (AI-Thinker) | 93/100 | LOW | 0 |
| HC-SR501 PIR Motion Sensor | 94/100 | LOW | 0 |
| SSD1306 OLED Display with ESP32 | 94/100 | LOW | 0 |
| HC-SR04 Ultrasonic Distance Sensor | 97/100 | LOW | 0 |

## 13.56 MHz RFID Key Fob: Reader Compatibility (`13-56mhz-rfid-key-fob`)

**Overall score:** 39/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 65/100
- SEO: 15/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Code
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects
- Missing Code

## DC Brushless Fan: Separate Power and Safe Setup (`dc-brushless-cooling-fan`)

**Overall score:** 39/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 65/100
- SEO: 15/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Code
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects
- Missing Code

## Mini DC Gear Motor: Power and First Rotation (`mini-dc-gear-motor`)

**Overall score:** 39/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 65/100
- SEO: 15/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Code
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects
- Missing Code

## pH 4 Buffer: Acidic Calibration Point (`ph-4-calibration-buffer`)

**Overall score:** 39/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 65/100
- SEO: 15/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Code
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects
- Missing Code

## pH 7 Buffer: Neutral Reference and Offset (`ph-7-calibration-buffer`)

**Overall score:** 39/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 65/100
- SEO: 15/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Code
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects
- Missing Code

## 3.5 mm Audio Jack: Map TRS Contacts (`3-5mm-audio-jack`)

**Overall score:** 40/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 65/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Code
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects
- Missing Code

## USB-A to USB-C Cable: Power Is Not Data (`usb-a-to-usb-c-cable`)

**Overall score:** 40/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 65/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Code
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects
- Missing Code

## Dupont Jumper Wires: Check Connections Before Power (`dupont-jumper-wires`)

**Overall score:** 41/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 75/100
- SEO: 15/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Code
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects
- Missing Code

## Electrolytic Capacitors: Polarity and Low-Voltage Power Support (`electrolytic-capacitors`)

**Overall score:** 41/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 75/100
- SEO: 15/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Code
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects
- Missing Code

## Active Buzzer Module: Safe ESP32 On/Off Control (`active-buzzer-module`)

**Overall score:** 43/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 85/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects

## microSD SPI Module: Read a File Safely (`microsd-card-module`)

**Overall score:** 43/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 85/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects

## MPU6050 Motion Sensor: ESP32 Acceleration and Gyroscope (`mpu6050-motion-sensor`)

**Overall score:** 43/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 85/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects

## TSOP38238 IR Receiver: Decode a Remote with ESP32 (`tsop38238-ir-receiver`)

**Overall score:** 43/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 85/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects

## VEML6075 UV Sensor: UVA, UVB and Estimated UV Index (`veml6075-uv-sensor`)

**Overall score:** 43/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 85/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects

## FT232R Serial Adapter: ESP32 UART Diagnostics (`ft232r-usb-ttl`)

**Overall score:** 45/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 95/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects

## MQ-135: Protected ESP32 Analog Readings (`mq135-air-quality-sensor`)

**Overall score:** 45/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 95/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects

## MQ-2: Protected ESP32 Analog Readings (`mq2-gas-smoke-sensor`)

**Overall score:** 45/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 95/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects

## NEO-6M GPS: Read UART Sentences Before Parsing (`neo-6m-gps`)

**Overall score:** 45/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 0/100
- Engineering: 95/100
- SEO: 20/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects

## WS2812B RGB Strip: One-Pixel ESP32 Test (`ws2812b-rgb-led-strip`)

**Overall score:** 47/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 15/100
- Engineering: 85/100
- SEO: 25/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides

## 2N2222 NPN Transistor: Switch a Small LED with ESP32 (`2n2222-npn-transistor`)

**Overall score:** 48/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 15/100
- Engineering: 95/100
- SEO: 25/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides

## MFRC522 RFID Reader: Read a Tag UID with ESP32 (`mfrc522-rfid-reader`)

**Overall score:** 48/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 15/100
- Engineering: 90/100
- SEO: 30/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides

## A4988 Stepper Driver: Current Limit and First Steps (`a4988-stepper-driver`)

**Overall score:** 49/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 10/100
- Engineering: 95/100
- SEO: 35/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Related Projects
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides
- Missing Related Projects

## APDS-9960 Sensor: ESP32 RGB, Light and Gesture Inputs (`apds9960-sensor`)

**Overall score:** 49/100 · **Priority:** HIGH

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 15/100
- Engineering: 85/100
- SEO: 40/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides

## L298N Motor Driver: Power, Enable and Safe Direction Test (`l298n-motor-driver`)

**Overall score:** 50/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 25/100
- Engineering: 95/100
- SEO: 25/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides

## Passive Buzzer: Piezo Assumptions and ESP32 Tones (`passive-buzzer`)

**Overall score:** 50/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 25/100
- Engineering: 95/100
- SEO: 25/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides

## Four-Lead RGB LED: Common Terminal and ESP32 Color Test (`rgb-led`)

**Overall score:** 50/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 25/100
- Teacher Experience: 25/100
- Engineering: 95/100
- SEO: 25/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Guides
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to 2+ related guides with descriptions.
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Guides

## IRLB8721 MOSFET: Buffered ESP32 Load Switching (`irlb8721-mosfet`)

**Overall score:** 51/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 35/100
- Teacher Experience: 20/100
- Engineering: 95/100
- SEO: 25/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Projects

## Solderless Breadboard: Connections and First LED Circuit (`solderless-breadboard`)

**Overall score:** 51/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 35/100
- Teacher Experience: 20/100
- Engineering: 95/100
- SEO: 25/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Projects

## SW-420: Observe Digital Vibration Events (`sw420-vibration-sensor`)

**Overall score:** 51/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 35/100
- Teacher Experience: 20/100
- Engineering: 95/100
- SEO: 25/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Related Projects
- Common Mistakes (recommended)
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Link to at least 1 related project with description.
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge
- Missing Related Projects

## MAX7219 LED Matrix: Power, Wiring and First Pattern (`max7219-led-matrix`)

**Overall score:** 54/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 35/100
- Teacher Experience: 45/100
- Engineering: 85/100
- SEO: 30/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge

## Reed Switch: ESP32 Magnetic Input and Debouncing (`reed-switch`)

**Overall score:** 54/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 35/100
- Teacher Experience: 45/100
- Engineering: 85/100
- SEO: 30/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge

## Analog Joystick: ESP32 Wiring and Axis Readings (`analog-joystick`)

**Overall score:** 56/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 35/100
- Teacher Experience: 45/100
- Engineering: 95/100
- SEO: 30/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge

## Discrete LEDs: Polarity, Resistors and ESP32 Blink (`discrete-leds`)

**Overall score:** 56/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 35/100
- Teacher Experience: 45/100
- Engineering: 95/100
- SEO: 30/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge

## Through-Hole Resistors: Values and ESP32 LED Wiring (`through-hole-resistors`)

**Overall score:** 56/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 35/100
- Teacher Experience: 45/100
- Engineering: 95/100
- SEO: 30/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge

## SG90 Micro Servo: External Power and ESP32 Pulses (`sg90-micro-servo`)

**Overall score:** 57/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 35/100
- Teacher Experience: 45/100
- Engineering: 85/100
- SEO: 45/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge

## Tactile Button: Terminal Pairing and ESP32 Input (`tactile-push-button`)

**Overall score:** 58/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 35/100
- Teacher Experience: 45/100
- Engineering: 95/100
- SEO: 40/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Common Mistakes (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge

## ESP32 DevKit: First Use, Power and GPIO Guide (`esp32-devkit`)

**Overall score:** 65/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 45/100
- Parent Experience: 50/100
- Teacher Experience: 60/100
- Engineering: 100/100
- SEO: 50/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- FAQ
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Common Mistakes (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".
- Add 3+ common_mistakes entries.
- Expand FAQs with natural SEO questions (What is…? How to connect…?).

### Warnings

- Missing Quick Facts
- Missing FAQ
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge

## 1-Channel Relay Module (`relay-module`)

**Overall score:** 66/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 55/100
- Parent Experience: 55/100
- Teacher Experience: 35/100
- Engineering: 95/100
- SEO: 70/100
- Accessibility: 85/100

### Missing sections

- Quick Facts
- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Technical Specifications (recommended)
- Datasheet (recommended)
- Mini Quiz (recommended)

### Recommendations

- Add at least 4 quick_facts tiles (Measures, Pins, Best for, Voltage or speed).
- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".

### Warnings

- Missing Quick Facts
- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge

## BME280 ESP32 Sensor Wiring and Code (`bme280`)

**Overall score:** 74/100 · **Priority:** MEDIUM

### Scores

- Child Experience: 75/100
- Parent Experience: 50/100
- Teacher Experience: 70/100
- Engineering: 100/100
- SEO: 65/100
- Accessibility: 85/100

### Missing sections

- Glossary
- Parent Tips
- Teacher Tips
- Challenge
- Mini Quiz (recommended)

### Recommendations

- Add 2+ FAQ entries prefixed "Glossary —".
- Add 2+ FAQ entries prefixed "Parent tips —" (safety, parts, time).
- Add 2+ FAQ entries prefixed "Teacher tips —" (period fit, objectives, assessment).
- Add 2+ FAQ entries prefixed "Challenge yourself —".

### Warnings

- Missing Glossary
- Missing Parent Tips
- Missing Teacher Tips
- Missing Challenge

## ESP32-CAM (AI-Thinker) (`esp32-cam`)

**Overall score:** 93/100 · **Priority:** LOW

### Scores

- Child Experience: 100/100
- Parent Experience: 80/100
- Teacher Experience: 100/100
- Engineering: 95/100
- SEO: 85/100
- Accessibility: 100/100

### Missing sections

- None

### Recommendations

- Minor polish only — align with BME280 depth where applicable.

## HC-SR501 PIR Motion Sensor (`pir-sensor`)

**Overall score:** 94/100 · **Priority:** LOW

### Scores

- Child Experience: 100/100
- Parent Experience: 80/100
- Teacher Experience: 100/100
- Engineering: 100/100
- SEO: 85/100
- Accessibility: 100/100

### Missing sections

- None

### Recommendations

- Minor polish only — align with BME280 depth where applicable.

## SSD1306 OLED Display with ESP32 (`ssd1306-oled`)

**Overall score:** 94/100 · **Priority:** LOW

### Scores

- Child Experience: 100/100
- Parent Experience: 80/100
- Teacher Experience: 100/100
- Engineering: 100/100
- SEO: 85/100
- Accessibility: 100/100

### Missing sections

- None

### Recommendations

- Minor polish only — align with BME280 depth where applicable.

## HC-SR04 Ultrasonic Distance Sensor (`hc-sr04`)

**Overall score:** 97/100 · **Priority:** LOW

### Scores

- Child Experience: 100/100
- Parent Experience: 100/100
- Teacher Experience: 100/100
- Engineering: 95/100
- SEO: 85/100
- Accessibility: 100/100

### Missing sections

- None

### Recommendations

- Minor polish only — align with BME280 depth where applicable.
