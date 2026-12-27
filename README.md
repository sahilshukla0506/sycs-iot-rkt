# Internet of Things (IoT) — SYCS (RKT College)

Complete study material, syllabus, journals, project synopsis structure, and **Practicals 1–10** (with GPIO pin tables, circuit diagrams, step-by-step setup guides, common mistakes & real-device consequences, and runnable Python scripts) for **S.Y. B.Sc. Computer Science (SYCS) — IoT Technologies** under **NEP** at **R. K. Talreja College**.

---

## Student Project Showcase & YouTube Demos

- **Synopses, Reports & Video Index (`student-project-synopsis` branch):** [Browse Student Projects](https://github.com/sahilshukla0506/sycs-iot-rkt/blob/student-project-synopsis/student-projects/README.md)
- **Student Project Demos Playlist (29 videos):** [Watch on YouTube](https://www.youtube.com/playlist?list=PLVT7KyJm9eeU)
- **Science Exhibition & National Science Day 2026 Playlist (5 videos):** [Open Playlist](https://www.youtube.com/playlist?list=PLFnH_YM1Kf-M)
  - [Principal Visit Highlight Reel (1m 10s)](https://youtu.be/dzPgscfBqGk)
  - [Top 8 SYCS IoT Demos — 4K Edit (1m 35s)](https://youtu.be/KBLuVc-bHQ0)
  - [Short Highlight Montage (1m 53s)](https://youtu.be/sZgE-yj71I8)
  - [Complete Highlights Documentary (3m 57s)](https://youtu.be/rSQHdrynVds)
  - [Full Archive Walkthrough — 112 Clips + 24 Photos (11m 41s)](https://youtu.be/yNiuUfTERNA)

---

## Raspberry Pi Lab Kit Setup, Photos & Disk Copy Guide

- **[lab-kit-setup/README.md](lab-kit-setup/README.md)** — hardware photos (`new-kit-carrier-pcb-2026.jpg`, full briefcase kit layout, live GPS test, MQ-2 wiring), verified GPIO pinout table, `raspi-config` + Python 3 `venv` setup, safety checklist, **SD card disk copy guide** (macOS/Windows/Linux), **49 deduplicated Python scripts**, and **5 reference books**.

---

## Syllabus & Index

| Document | Description | Link |
| :--- | :--- | :--- |
| Practical Syllabus | Module 1 (Networking) & Module 2 (IoT Technologies) | [iot-practical-syllabus.pdf](syllabus/iot-practical-syllabus.pdf) |
| SYCS Practical Index | Official RKT College SYBSc CS 2025–26 index (10 practicals) | [iot-technologies-index.pdf](syllabus/iot-technologies-index.pdf) |

---

## Theory Notes & Guides

| Material | Link |
| :--- | :--- |
| Chapter 1 — Fundamentals of IoT | [chapter-1-fundamentals-of-iot.pdf](notes/chapter-1-fundamentals-of-iot.pdf) |
| Chapter 2 — System on Chip (SoC) | [chapter-2-soc.pdf](notes/chapter-2-soc.pdf) |
| Chapter 3 — Different Types of IoT SoC Platforms | [chapter-3-iot-soc-platforms.pdf](notes/chapter-3-iot-soc-platforms.pdf) |
| Chapters 1–3 Complete Q&A Notes | [iot-chapters-1-to-3-qa-notes.pdf](notes/iot-chapters-1-to-3-qa-notes.pdf) |
| IoT Architecture | [iot-architecture.pdf](notes/iot-architecture.pdf) |
| Stepper Motor Guide | [stepper-motor-guide.pdf](notes/stepper-motor-guide.pdf) |

---

## Project Synopsis & Journals

| Document | Notes | Link |
| :--- | :--- | :--- |
| **SYCS IoT Journal** | Compiled SYCS IoT practical journal | [sycs-iot-journal.pdf](journals/sycs-iot-journal.pdf) |
| Printouts | Ready-to-print diagrams/sheets | [printouts.pdf](journals/printouts.pdf) |
| TYIT Sem 5 IoT Journal *(Reference)* | Included **for reference only** from the previous-year TYIT syllabus (before IoT was introduced in SYCS under the new NEP syllabus) | [tyit-sem5-iot-journal-reference.pdf](journals/tyit-sem5-iot-journal-reference.pdf) |
| SYCS IoT Project Synopsis Structure | Format for project approval & planning | [sycs-iot-project-synopsis-structure.docx](project/sycs-iot-project-synopsis-structure.docx) |
| Documentation Guide | How to write IoT project documentation (+ PlantUML basics) | [documentation-guide.pdf](project/documentation-guide.pdf) |

---

## Practicals 1–10 (GPIO Pinouts, Diagrams, Mistakes & Python Code)

Every practical folder includes:
- Its original handout PDF (`.docx` for Practical 4)
- Separate runnable **Python (`.py`)** script(s)
- A detailed `README.md` with **GPIO pin connection table** (BCM + physical pin), **circuit/wiring diagram**, **step-by-step instructions**, and **common mistakes with real-world consequences on actual IoT hardware**

| # | Practical | Key Hardware / Tech | Code File(s) |
| :---: | :--- | :--- | :--- |
| 1 | [Preparing the IoT Hardware](practicals/practical-01-preparing-iot-hardware/) | Raspberry Pi OS, 40-pin GPIO map | Setup guide |
| 2 | [GPIO — Light the LED (With & Without Button)](practicals/practical-02-gpio-led-and-button/) | LED + 220Ω, push button (`PUD_UP`) | `led_blink.py`, `led_button_toggle.py`, `dual_button_led.py`, `edge_detect_toggle.py` |
| 3 | [SPI / CSI — Camera Module Integration](practicals/practical-03-spi-camera-module/) | Pi Camera Module (CSI ribbon) | `camera_image.py`, `camera_video.py` |
| 4 | [8×8 LED Grid Control](practicals/practical-04-8x8-led-matrix/) | MAX7219 8×8 matrix (SPI0) | `scroll_text.py`, `vertical_pattern.py`, `header_pattern.py` |
| 5 | [PWM — Stepper Motor Control](practicals/practical-05-pwm-stepper-motor/) | 28BYJ-48 + ULN2003 / L293D driver | `stepper.py` |
| 6 | [Node-RED for IoT Dashboard](practicals/practical-06-node-red-dashboard/) | Node-RED, LED (`GPIO17`), DHT11 (`GPIO4`) | `temperature_sender.py` |
| 7 | [Sensor Integration (Analog & Digital)](practicals/practical-07-sensor-integration/) | DHT11, LDR, MQ gas, MCP3008 ADC (SPI), LCD (I2C) | `sensor_integration.py` |
| 8 | [Web Trigger — Control GPIO from Flask](practicals/practical-08-web-trigger-flask-gpio/) | Flask server, 3 LEDs + 220Ω | `web_gpio_control.py` |
| 9 | [IoT Protocol — Send Sensor Data Online](practicals/practical-09-iot-protocol-cloud/) | DHT11, HTTP GET, ThingSpeak | `sensor_cloud_publish.py` |
| 10 | [Integration — Smart Monitoring System](practicals/practical-10-smart-monitoring-system/) | DHT11, LED, relay + DC fan, ThingSpeak | `smart_weather_station.py` |

---

## General Hardware Safety Reminders
- **Raspberry Pi GPIO pins are strictly 3.3V-tolerant** — never connect 5V outputs directly to GPIO.
- **Always use a 220Ω–330Ω resistor in series with LEDs.**
- **Never drive motors, fans, or bare relays straight from GPIO** — use a driver (`ULN2003`/`L293D`) or relay module with an external power supply and common `GND`.
- **Power OFF before wiring** or connecting camera ribbon cables, and shut down safely with `sudo shutdown -h now`.
- **Never commit real API keys** (e.g., ThingSpeak Write API Key) to a public GitHub repository — use `export THINGSPEAK_API_KEY=...`.
