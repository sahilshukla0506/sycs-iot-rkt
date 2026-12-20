# Practical 10: Integration — Smart Monitoring System (Smart Weather Station)

> **Source handout:** [`iot-practical-10.pdf`](iot-practical-10.pdf)

## Aim
To build an end-to-end **Smart Weather Station** combining a sensor (`DHT11`), local actuators (alert LED + relay-driven fan triggered above `30°C`), HTTP communication, and ThingSpeak cloud logging with timestamps.

## Files in This Practical
| File | Description |
| :--- | :--- |
| [`smart_weather_station.py`](smart_weather_station.py) | Reads `DHT11`, controls alert LED (`GPIO17`) & fan relay (`GPIO27`), and uploads readings to ThingSpeak |

## Components Required
- Raspberry Pi + active internet connection
- `DHT11` temperature & humidity sensor
- Alert LED + **220Ω resistor**
- **5V Relay Module** (or transistor driver with flyback diode) + **5V DC mini fan**
- External 5V supply recommended for the fan
- Breadboard, jumper wires, ThingSpeak account

## GPIO Connection Table (`GPIO.BCM`)

| Component | Pin | Raspberry Pi Pin (BCM) | Physical Pin | Notes |
| :--- | :--- | :---: | :---: | :--- |
| `DHT11` | `VCC` / `GND` / `DATA` | `3.3V` / `GND` / `GPIO4` | Pin 1 / 6 / 7 | 10kΩ pull-up on bare sensor |
| Alert LED | Anode / Cathode | `GPIO17` (via **220Ω**) / `GND` | Pin 11 / 9 | Turns ON when `temp > 30°C` |
| Relay Module | `IN` | `GPIO27` | Pin 13 | Control signal |
| Relay Module | `VCC` / `GND` | `5V` / `GND` | Pin 2 / 14 | Check if module is active-HIGH or active-LOW |
| DC Fan | `+` / `-` | Relay `NO` & `COM` / External Supply | — | Use separate supply for larger fans |

## Circuit Diagram

```mermaid
flowchart LR
    DHT["DHT11 (3.3V, GND)"] --> G4["RPi GPIO4 (Pin 7)"]
    G17["RPi GPIO17 (Pin 11)"] --> R220["220Ω"] --> LED["Alert LED"] --> GND["RPi GND"]
    G27["RPi GPIO27 (Pin 13)"] --> REL["5V Relay Module (VCC=5V, GND)"]
    EXT["External 5V Supply"] --> FAN["DC Mini Fan"]
    REL -- "COM / NO Switch" --> FAN
    PI["Raspberry Pi"] -- "HTTP GET (>15s)" --> TS["ThingSpeak Cloud"]
```

## Step-by-Step Procedure
1. Power OFF the Pi and wire the `DHT11` (`GPIO4`), LED (`GPIO17` + 220Ω), and relay module (`GPIO27`, `5V`, `GND`).
2. Wire the DC fan through the relay's **`COM`** and **`NO` (Normally Open)** terminals with its power supply.
3. Install libraries:
   ```bash
   pip3 install Adafruit_DHT RPi.GPIO requests
   ```
4. Set your ThingSpeak Write API Key:
   ```bash
   export THINGSPEAK_API_KEY="YOUR_WRITE_API_KEY"
   python3 smart_weather_station.py
   ```
5. Test with a gentle heat source above `30°C` to verify LED + fan turn ON automatically and readings appear on ThingSpeak.

## Common Mistakes & Real-Device Consequences

| Mistake | Real-Device Consequence |
| :--- | :--- |
| **Driving a DC fan or bare relay coil directly from `GPIO27` (without relay module/transistor + flyback diode)** | Excess current and **inductive kickback voltage spike** → **permanently kills the Raspberry Pi GPIO / SoC** |
| **Active-LOW relay confusion** | Most cheap blue 5V relay boards turn ON when `IN = LOW` — fan stays ON below threshold and OFF when overheating! |
| **Wiring AC mains carelessly on the relay contacts** | **Severe shock / fire hazard** — keep student labs strictly at **5V/12V DC** |
| **No hysteresis around `30°C`** | When temp hovers at `30.0°C`, the relay rapidly chatters ON/OFF → **prematurely wears out relay contacts and stresses the fan** |
| **Powering a high-current fan from Pi `5V` pin** | Sudden motor startup spike drops rail voltage → **Pi reboots & SD card corruption** |
| Committing live ThingSpeak API keys to GitHub | Anyone can poison your weather channel with fake data |
