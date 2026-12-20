# Practical 4: 8×8 LED Grid Control (MAX7219 via SPI)

> **Source handout:** [`iot-practical-04.docx`](iot-practical-04.docx) *(no PDF version existed in the original folder)*

## Aim
1. To interface an 8×8 LED matrix module (`MAX7219`) with Raspberry Pi using **SPI**.
2. To display scrolling text and animated binary bitmap patterns (`SMILE`, `HEART`).

## Files in This Practical
| File | Description |
| :--- | :--- |
| [`scroll_text.py`](scroll_text.py) | Scrolls `" SMILE  <3  HEART "` across the 8×8 matrix |
| [`vertical_pattern.py`](vertical_pattern.py) | Vertically scrolls between `SMILE` and `HEART` bitmap patterns |
| [`header_pattern.py`](header_pattern.py) | Alternates displaying `SMILE` and `HEART` every 2 seconds |

## Components Required
- Raspberry Pi
- MAX7219 8×8 LED Matrix Module
- Female-to-female jumper wires

## GPIO Connection Table (SPI0)

| MAX7219 Pin | Raspberry Pi Pin (BCM) | Physical Pin | Function |
| :--- | :---: | :---: | :--- |
| `VCC` | `5V` | Pin 2 | Power supply |
| `GND` | `GND` | Pin 6 | Ground |
| `DIN` | `GPIO10` (`MOSI`) | Pin 19 | SPI Data In (Pi → Matrix) |
| `CS` | `GPIO8` (`CE0`) | Pin 24 | SPI Chip Select |
| `CLK` | `GPIO11` (`SCLK`) | Pin 23 | SPI Clock |

## Circuit Diagram

```mermaid
flowchart LR
    P5V["RPi 5V (Pin 2)"] --> VCC["MAX7219 VCC"]
    PGND["RPi GND (Pin 6)"] --> GND["MAX7219 GND"]
    G10["RPi GPIO10 / MOSI (Pin 19)"] --> DIN["MAX7219 DIN"]
    G8["RPi GPIO8 / CE0 (Pin 24)"] --> CS["MAX7219 CS"]
    G11["RPi GPIO11 / SCLK (Pin 23)"] --> CLK["MAX7219 CLK"]
```

## Step-by-Step Procedure
1. Power OFF the Raspberry Pi and wire the 5 pins exactly to the **SPI0** header pins above.
2. Power ON and enable SPI:
   ```bash
   sudo raspi-config
   # Interface Options -> SPI -> Enable -> Reboot
   ```
3. Confirm the SPI kernel module is loaded:
   ```bash
   lsmod | grep spi
   ```
4. Install `luma.led_matrix`:
   ```bash
   sudo apt update && sudo apt install -y python3-pip
   pip3 install luma.led_matrix
   ```
5. Run the programs:
   ```bash
   python3 scroll_text.py
   python3 vertical_pattern.py
   python3 header_pattern.py
   ```

## Common Mistakes & Real-Device Consequences

| Mistake | Real-Device Consequence |
| :--- | :--- |
| Connecting `DIN` / `CS` / `CLK` to random non-SPI GPIOs | Matrix stays completely blank or shows random garbage pixels |
| Forgetting to enable SPI in `raspi-config` | Script crashes with `FileNotFoundError: /dev/spidev0.0` |
| **Swapping `VCC` (`5V`) and `GND`** | **Permanently burns out the MAX7219 driver IC** and can trip/damage the Pi's 5V rail |
| Daisy-chaining multiple MAX7219 matrices at full brightness off one Pi 5V pin | High current draw (up to ~300 mA+ per matrix) → **Pi voltage drop, flickering LEDs, or sudden reboot** |
| Wrong `block_orientation` value (`-90` vs `0` vs `90`) | Text appears rotated/upside-down across cascaded modules |
| Connecting to `DOUT` instead of `DIN` on the matrix | Data never enters the shift register — display stays blank |
