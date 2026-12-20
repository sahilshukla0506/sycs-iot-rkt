# Practical 2: GPIO — Light the LED (With and Without Button)

> **Source handout:** [`iot-practical-02.pdf`](iot-practical-02.pdf)

## Aim
1. To blink an LED using Python (`RPi.GPIO`) on Raspberry Pi.
2. To toggle an LED ON/OFF using a push button (with internal pull-up resistor).

## Files in This Practical
| File | Description |
| :--- | :--- |
| [`led_blink.py`](led_blink.py) | Part 1: Blinks LED on `GPIO20` every 0.5 s |
| [`led_button_toggle.py`](led_button_toggle.py) | Part 2: Push button on `GPIO16` toggles LED on `GPIO20` |
| [`dual_button_led.py`](dual_button_led.py) | Bonus: Two push buttons (`GPIO19`, `GPIO16`) controlling two LEDs (`GPIO20`, `GPIO21`) |
| [`edge_detect_toggle.py`](edge_detect_toggle.py) | Bonus: Clean `HIGH → LOW` edge-detected toggle with debounce |

## Components Required
- Raspberry Pi (with Raspberry Pi OS)
- LED (1× for Part 1–2; 2× for bonus)
- **220Ω resistor** (1× per LED)
- Push button (momentary tactile switch)
- Breadboard and jumper wires

## GPIO Connection Table (`GPIO.BCM` numbering)

| Component | Pin | Raspberry Pi BCM | Physical Pin | Notes |
| :--- | :--- | :---: | :---: | :--- |
| LED 1 | Anode (`+`, long leg) | `GPIO20` | Pin 38 | Connect **in series with 220Ω resistor** |
| LED 1 | Cathode (`-`, flat side) | `GND` | Pin 39 | Common ground |
| Button 1 | One leg | `GPIO16` | Pin 36 | Internal pull-up (`GPIO.PUD_UP`) enabled in code |
| Button 1 | Opposite leg | `GND` | Pin 34 | Pressed = `LOW (0)` |
| LED 2 *(bonus)* | Anode (`+`) via 220Ω | `GPIO21` | Pin 40 | Used in `dual_button_led.py` |
| Button 2 *(bonus)* | One leg | `GPIO19` | Pin 35 | Other leg to `GND` (Pin 34) |

## Circuit Diagram

```mermaid
flowchart LR
    G20["RPi GPIO20 (Pin 38)"] --> R1["220Ω Resistor"] --> LED["LED (+ Anode → - Cathode)"] --> GND1["RPi GND (Pin 39)"]
    G16["RPi GPIO16 (Pin 36, PUD_UP)"] --> BTN["Push Button"] --> GND2["RPi GND (Pin 34)"]
```

```text
Raspberry Pi                  Breadboard
GPIO20 (Pin 38) ----[ 220Ω ]----|>|---- GND (Pin 39)
                                LED

GPIO16 (Pin 36) ----[ Push Button ]---- GND (Pin 34)
 (internal PUD_UP = HIGH when open, LOW when pressed)
```

## Step-by-Step Procedure
1. **Power OFF** the Raspberry Pi before wiring.
2. Connect the LED anode (longer leg) to `GPIO20` through the **220Ω resistor**, and the cathode (shorter leg / flat edge) to `GND`.
3. For Part 2, connect the push button across `GPIO16` and `GND`.
4. Boot the Pi and verify `RPi.GPIO`:
   ```bash
   sudo apt update
   sudo apt install python3-rpi.gpio
   ```
5. Run the scripts:
   ```bash
   python3 led_blink.py
   python3 led_button_toggle.py
   ```
6. Stop cleanly with **`Ctrl + C`** so `GPIO.cleanup()` resets the pins.

## Common Mistakes & Real-Device Consequences

| Mistake | Real-Device Consequence |
| :--- | :--- |
| **Omitting the 220Ω resistor** in series with the LED | LED draws excessive current → **burns out LED immediately and can permanently kill the Raspberry Pi GPIO pin** (max ~16 mA per pin) |
| Reversing LED polarity (`+`/`-` swapped) | LED does not light up (no immediate damage at 3.3V, but circuit appears broken) |
| **Omitting `GPIO.PUD_UP` (floating input pin)** | Pin picks up stray electromagnetic noise → LED flickers/toggles randomly without pressing the button |
| Connecting button across `3.3V`/`5V` and `GND` directly | Dead short circuit → **Pi resets instantly or blows power rail/PMIC** |
| Holding button down without edge detection (`led_button_toggle.py`) | Rapidly toggles ON/OFF repeatedly every 0.3 s (compare with `edge_detect_toggle.py`) |
| Missing `GPIO.cleanup()` on exit | Pins stay stuck as `OUTPUT HIGH` or throw "channel already in use" warnings on next run |
