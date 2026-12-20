# Practical 8: Web Trigger — Control GPIO from Flask Web Server

> **Source handout:** [`iot-practical-08.pdf`](iot-practical-08.pdf)

## Aim
To host a lightweight **Flask** web server on Raspberry Pi to turn **3 LEDs** (`GPIO17`, `GPIO27`, `GPIO22`) ON/OFF from any browser on the local network with live status feedback.

## Files in This Practical
| File | Description |
| :--- | :--- |
| [`web_gpio_control.py`](web_gpio_control.py) | Flask app exposing `/`, `/on/<led>`, and `/off/<led>` routes on port `5000` |

## Components Required
- Raspberry Pi connected to local Wi-Fi / Ethernet
- 3 LEDs + **3× 220Ω resistors**
- Breadboard and jumper wires
- Phone or laptop browser on the **same network**

## GPIO Connection Table (`GPIO.BCM`)

| Component | Pin | Raspberry Pi Pin (BCM) | Physical Pin |
| :--- | :--- | :---: | :---: |
| LED 1 (Red) | Anode via **220Ω** | `GPIO17` | Pin 11 |
| LED 2 (Yellow) | Anode via **220Ω** | `GPIO27` | Pin 13 |
| LED 3 (Green) | Anode via **220Ω** | `GPIO22` | Pin 15 |
| LED 1, 2, 3 | Cathodes | `GND` | Pin 9 / 14 |

## Circuit Diagram

```mermaid
flowchart LR
    BR["Phone / Laptop Browser (LAN)"] -- "HTTP :5000" --> FL["Flask Server (RPi)"]
    FL --> G17["GPIO17 (Pin 11)"] --> R1["220Ω"] --> L1["LED 1"] --> GND["RPi GND (Pin 9)"]
    FL --> G27["GPIO27 (Pin 13)"] --> R2["220Ω"] --> L2["LED 2"] --> GND
    FL --> G22["GPIO22 (Pin 15)"] --> R3["220Ω"] --> L3["LED 3"] --> GND
```

## Step-by-Step Procedure
1. Power OFF the Pi and wire all 3 LEDs with **separate 220Ω resistors** to `GPIO17`, `GPIO27`, `GPIO22`, and common `GND`.
2. Boot the Pi and install Flask:
   ```bash
   pip3 install flask
   ```
3. Find the Pi's IP address:
   ```bash
   hostname -I
   ```
4. Run the server:
   ```bash
   python3 web_gpio_control.py
   ```
5. Open `http://<RaspberryPi_IP>:5000` on any laptop or phone on the same Wi-Fi/LAN.
6. Click **ON** / **OFF** buttons and confirm both the physical LEDs and displayed status update immediately.

## Common Mistakes & Real-Device Consequences

| Mistake | Real-Device Consequence |
| :--- | :--- |
| **Using a single resistor for all 3 LEDs on `GND` instead of 1 per LED** | Brightness drops unevenly when multiple LEDs turn ON, and mismatched LED colors draw unbalanced current |
| **Omitting 220Ω resistors completely** | Excess current across 3 simultaneous pins can quickly exceed the Pi's GPIO bank rating → **permanent GPIO damage** |
| Leaving `host='127.0.0.1'` instead of `'0.0.0.0'` | Webpage opens only on the Pi itself — phones/laptops on the LAN get "Connection refused" |
| Running Flask with `debug=True` alongside `RPi.GPIO` | Auto-reloader spawns two processes that fight over GPIO pins |
| **Exposing port `5000` directly to the public internet without authentication** | **Anyone online can toggle physical relays/appliances attached to your Pi** (critical real-world IoT security risk!) |
| Accessing via `https://` instead of `http://` | Fails to load because Flask's dev server runs plain HTTP |
