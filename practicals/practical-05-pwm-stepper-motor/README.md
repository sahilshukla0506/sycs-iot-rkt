# Practical 5: PWM — Stepper Motor Control

> **Source handout:** [`iot-practical-05.pdf`](iot-practical-05.pdf) · **Extra reference:** [`notes/stepper-motor-guide.pdf`](../../notes/stepper-motor-guide.pdf)
> *(Note: The original PDF mixes `ULN2003` unipolar and `L293D` bipolar diagrams, and its conclusion mistakenly mentions a TM1637 7-segment display. Both pinouts are documented cleanly below.)*

## Aim
To interface a stepper motor with Raspberry Pi using a driver board (`ULN2003` for 28BYJ-48 unipolar, or `L293D` for bipolar) and control stepping sequence and speed in Python.

## Files in This Practical
| File | Description |
| :--- | :--- |
| [`stepper.py`](stepper.py) | Drives the 4-phase stepper sequence on `GPIO17, 18, 27, 22` with configurable `delay` |

## Components Required
- Raspberry Pi
- Stepper motor (`28BYJ-48` unipolar + `ULN2003` driver, **or** bipolar stepper + `L293D` driver)
- Female-to-female jumper wires
- External **5V power supply** (strongly recommended instead of drawing motor current from Pi)

## GPIO Connection Table (`GPIO.BCM`)

### Option A — Unipolar (`28BYJ-48` + `ULN2003`)
| Raspberry Pi Pin (BCM) | Physical Pin | ULN2003 Pin |
| :---: | :---: | :--- |
| `GPIO17` | Pin 11 | `IN1` |
| `GPIO18` | Pin 12 | `IN2` |
| `GPIO27` | Pin 13 | `IN3` |
| `GPIO22` | Pin 15 | `IN4` |
| External `+5V` *(or Pi `5V` Pin 2 for light demo)* | — | `VCC` |
| Common `GND` (External `GND` + Pi `GND`) | Pin 6 | `GND` |

### Option B — Bipolar (`L293D` driver, as drawn in handout)
| Raspberry Pi / Supply | Pin | Connects To |
| :--- | :---: | :--- |
| Raspberry Pi | `GPIO17` / `18` / `27` / `22` | `L293D` `A1`, `A2`, `B1`, `B2` |
| Raspberry Pi | `5V` (Pin 2) | `L293D` `VCC` (logic) & `EN` |
| External Motor Supply | `+5V`–`9V` | `L293D` `+V` (motor power) |
| Common Ground | `GND` | `L293D` `GND` + Pi `GND` + Supply `–V` |
| Stepper Motor | Coil A / Coil B | `MA–MA` / `MB–MB` |

## Circuit Diagram

```mermaid
flowchart LR
    G17["RPi GPIO17 (Pin 11)"] --> IN1["Driver IN1 / A1"]
    G18["RPi GPIO18 (Pin 12)"] --> IN2["Driver IN2 / A2"]
    G27["RPi GPIO27 (Pin 13)"] --> IN3["Driver IN3 / B1"]
    G22["RPi GPIO22 (Pin 15)"] --> IN4["Driver IN4 / B2"]
    EXT["External 5V Supply"] --> VCC["Driver Motor VCC"]
    GND["Common GND (Pi + Supply)"] --> DGND["Driver GND"]
    IN1 & IN2 & IN3 & IN4 --> DRV["ULN2003 / L293D"] --> MOT["Stepper Motor Coils"]
```

## Step-by-Step Procedure
1. Power OFF the Raspberry Pi.
2. Plug the 28BYJ-48's 5-pin JST connector into the `ULN2003` board (keyed — fits one way only).
3. Wire `GPIO17`, `18`, `27`, `22` to `IN1`–`IN4`.
4. Connect the external **5V supply** to driver `VCC`/`GND`, **and tie the supply GND to Raspberry Pi GND** (common ground!).
5. Boot the Pi and run:
   ```bash
   python3 stepper.py
   ```
6. Experiment with `delay = 0.005` (decrease slightly for faster speed; reverse `sequence` list to reverse direction). Stop with **`Ctrl + C`**.

## Common Mistakes & Real-Device Consequences

| Mistake | Real-Device Consequence |
| :--- | :--- |
| **Connecting a stepper motor directly to Raspberry Pi GPIO pins (no driver)** | Motor coils draw hundreds of mA and generate **inductive back-EMF spikes** → **immediately burns out the Raspberry Pi GPIOs / SoC** |
| **Powering multiple motors directly from Pi `5V` pin** | Voltage sag causes brownouts, random reboots, and **microSD card corruption** |
| **Forgetting common ground (`GND`)** between external power supply and Pi | Logic signals have no reference → motor vibrates erratically, gets hot, or does not step |
| Setting `delay` too small (e.g., `0.0001`) | Motor buzzes/stalls in place and overheats because rotor cannot keep up with coil switching |
| Leaving coils energized after exit (missing `GPIO.cleanup()`) | Stepper motor and driver chip **overheat significantly** while idle |
| Mixing up coil wire pairs (`A1/A2/B1/B2`) | Shaft jitters back and forth instead of rotating smoothly |
