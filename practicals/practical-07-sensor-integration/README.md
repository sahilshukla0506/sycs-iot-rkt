# Practical 7: Sensor Integration — Analog & Digital Sensors

> **Source handout:** [`iot-practical-07.pdf`](iot-practical-07.pdf)

## Aim
To interface multiple sensors — digital (`DHT11`) and analog (`LDR` and `MQ`-series gas sensor via `MCP3008` ADC) — with Raspberry Pi, display readings, and trigger an alert LED when temperature exceeds a threshold (`30°C`).

## Files in This Practical
| File | Description |
| :--- | :--- |
| [`sensor_integration.py`](sensor_integration.py) | Reads `DHT11` (`GPIO4`), `LDR` (`MCP3008 CH0`), `MQ` gas sensor (`MCP3008 CH1`), and triggers LED on `GPIO17` above `30°C` |

## Components Required
- Raspberry Pi
- `DHT11` temperature & humidity sensor
- `LDR` sensor + **10kΩ resistor** (voltage divider)
- `MQ`-series gas sensor module (e.g., MQ-2 / MQ-135)
- **`MCP3008` 10-bit SPI ADC IC** *(required because Raspberry Pi has no built-in analog inputs)*
- LED + **220Ω resistor**
- Optional: 16×2 I2C LCD display
- Breadboard and jumper wires

## GPIO Connection Table (`GPIO.BCM`)

| Component | Pin | Raspberry Pi Pin (BCM) | Physical Pin | Notes |
| :--- | :--- | :---: | :---: | :--- |
| `DHT11` | `VCC` / `GND` / `DATA` | `3.3V` / `GND` / `GPIO4` | Pin 1 / 6 / 7 | 10kΩ pull-up on bare sensor |
| Alert LED | Anode / Cathode | `GPIO17` (via **220Ω**) / `GND` | Pin 11 / 9 | Turns ON when `temp > 30°C` |
| `MCP3008` | `VDD` & `VREF` | **`3.3V`** | Pin 17 | **CRITICAL: Use 3.3V, NOT 5V!** |
| `MCP3008` | `AGND` & `DGND` | `GND` | Pin 20 | Tie both grounds together |
| `MCP3008` | `CLK` | `GPIO11` (`SCLK`) | Pin 23 | SPI0 Clock |
| `MCP3008` | `DOUT` | `GPIO9` (`MISO`) | Pin 21 | ADC → Pi |
| `MCP3008` | `DIN` | `GPIO10` (`MOSI`) | Pin 19 | Pi → ADC |
| `MCP3008` | `CS/SHDN` | `GPIO8` (`CE0`) | Pin 24 | Chip Select |
| `LDR` divider | Midpoint | `MCP3008 CH0` | — | `3.3V → LDR → CH0 → 10kΩ → GND` |
| `MQ` gas sensor | `AOUT` | `MCP3008 CH1` | — | **Scale 5V `AOUT` down with voltage divider if sensor runs on 5V!** |
| I2C LCD *(opt.)* | `SDA` / `SCL` / `VCC` / `GND` | `GPIO2` / `GPIO3` / `5V` / `GND` | Pin 3 / 5 / 2 / 6 | Enable I2C in `raspi-config` |

## Circuit Diagram

```mermaid
flowchart LR
    DHT["DHT11 (3.3V, GND)"] --> G4["RPi GPIO4 (Pin 7)"]
    G17["RPi GPIO17 (Pin 11)"] --> R220["220Ω"] --> LED["Alert LED"] --> GND["GND"]
    LDR["LDR + 10kΩ Divider (3.3V)"] --> CH0["MCP3008 CH0"]
    MQ["MQ Gas AOUT (≤3.3V!)"] --> CH1["MCP3008 CH1"]
    CH0 & CH1 --> ADC["MCP3008 ADC (VDD/VREF=3.3V)"]
    ADC -- "CLK/DOUT/DIN/CS" --> SPI["RPi SPI0 (GPIO11/9/10/8)"]
    LCD["Optional 16x2 I2C LCD"] -- "SDA/SCL" --> I2C["RPi I2C (GPIO2/3)"]
```

## Step-by-Step Procedure
1. Power OFF the Pi and wire all components strictly checking that **`MCP3008` `VDD`/`VREF` = `3.3V`**.
2. Boot the Pi and enable **SPI** (and **I2C** if using the LCD):
   ```bash
   sudo raspi-config
   # Interface Options -> SPI -> Enable (and I2C -> Enable) -> Reboot
   ```
3. Install required Python libraries:
   ```bash
   pip3 install spidev Adafruit_DHT
   ```
4. Run:
   ```bash
   python3 sensor_integration.py
   ```
5. Gently warm the `DHT11` (e.g., hold near fingers/warm air) to watch the LED turn ON above `30°C`.

## Common Mistakes & Real-Device Consequences

| Mistake | Real-Device Consequence |
| :--- | :--- |
| **Connecting `MCP3008` `VDD`/`VREF` to `5V` instead of `3.3V`** | `MCP3008 DOUT` outputs **5V logic** directly into `GPIO9 (MISO)` → **can permanently destroy the Raspberry Pi GPIO / SoC** |
| **Connecting an analog `MQ` gas sensor `AOUT` directly to a Pi GPIO** | Raspberry Pi GPIOs are digital-only & 3.3V max → useless readings or **fried GPIO pin** (use `MCP3008` + voltage divider for 5V `AOUT`) |
| Ignoring MQ heater current draw (150–180 mA at 5V) | MQ sensors get hot normally and draw substantial current; multiple sensors on weak power can cause Pi brownouts |
| Connecting `MCP3008` chip backwards (notch orientation wrong) | Swaps power/ground/channels → **can overheat or burn out the MCP3008 IC** |
| Leaving `AGND` or `DGND` disconnected | Readings float wildly / jump randomly between `0` and `1023` |
| Forgetting `spi.close()` and `GPIO.cleanup()` in `finally:` | Leaves SPI device/GPIO pins busy on exit |
