# Practical 1: Preparing the IoT Hardware (Raspberry Pi & OS Setup)

> **Source handout:** [`iot-practical-01.pdf`](iot-practical-01.pdf)

## Aim
To prepare the IoT hardware by installing Raspberry Pi OS (Raspbian) on a microSD card, understanding the Raspberry Pi board layout and 40-pin GPIO header, and verifying basic connectivity (HDMI, keyboard, mouse, Ethernet/Wi-Fi).

## Components & Software Required
- **Hardware:** Raspberry Pi (3B / 3B+ / 4 / 5), official power adapter (5V/3A for Pi 4, 5V/5A USB-C for Pi 5, 5V/2.5A MicroUSB for Pi 3B+), microSD card (16–32 GB recommended), card reader, Micro-HDMI/HDMI cable, monitor, keyboard, mouse
- **Software:** Raspberry Pi Imager (recommended), VNC Viewer (optional headless desktop)

## 40-Pin GPIO Header Reference (Quick Safety Guide)
```text
     3V3  (1) (2)  5V
   GPIO2  (3) (4)  5V          ← I2C SDA
   GPIO3  (5) (6)  GND         ← I2C SCL
   GPIO4  (7) (8)  GPIO14      ← UART TXD
     GND  (9) (10) GPIO15      ← UART RXD
  GPIO17 (11) (12) GPIO18      ← PWM0
  GPIO27 (13) (14) GND
  GPIO22 (15) (16) GPIO23
     3V3 (17) (18) GPIO24
  GPIO10 (19) (20) GND         ← SPI0 MOSI
   GPIO9 (21) (22) GPIO25      ← SPI0 MISO
  GPIO11 (23) (24) GPIO8       ← SPI0 SCLK / CE0
     GND (25) (26) GPIO7       ← SPI0 CE1
   GPIO0 (27) (28) GPIO1
   GPIO5 (29) (30) GND
   GPIO6 (31) (32) GPIO12      ← PWM0
  GPIO13 (33) (34) GND         ← PWM1
  GPIO19 (35) (36) GPIO16
  GPIO26 (37) (38) GPIO20
     GND (39) (40) GPIO21
```

## Connection Diagram

```mermaid
flowchart LR
    PWR["Power Adapter (5V)"] --> PI["Raspberry Pi Board"]
    SD["microSD Card (RPi OS)"] --> PI
    MON["Monitor (HDMI)"] --> PI
    KB["Keyboard & Mouse (USB)"] --> PI
    NET["Router (Ethernet / Wi-Fi)"] --> PI
```

## Step-by-Step Setup
1. Download and install **Raspberry Pi Imager** from `https://www.raspberrypi.com/software/`.
2. Insert the microSD card into your PC using a card reader *(back up any files first — flashing erases the card)*.
3. Choose **OS** → *Raspberry Pi OS (Desktop)* (or *Lite* for headless server setups).
4. Choose **Storage** → select your microSD card carefully.
5. Optional: Click the gear/settings icon to pre-configure hostname, username/password, Wi-Fi, and SSH.
6. Click **Write** and wait for writing + verification to complete, then safely eject.
7. Insert the microSD card into the underside slot of the Raspberry Pi.
8. Connect HDMI, keyboard, mouse, Ethernet (optional), and **power last**.
9. Complete first-boot wizard and run in Terminal:
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

## Common Mistakes & Real-Device Consequences

| Mistake | Real-Device Consequence |
| :--- | :--- |
| Pulling power cable out without shutting down | Corrupts the microSD card filesystem — Pi may fail to boot (use `sudo shutdown -h now`) |
| Using a weak phone charger (e.g., 5V/1A) | Under-voltage lightning bolt icon, random reboots, unstable Wi-Fi/USB, and SD card corruption |
| Inserting/removing the microSD card while powered ON | Electrical corruption or broken card slot pins |
| Placing the bare Raspberry Pi on a metal desk / conductive surface | Shorts solder joints on the underside → **permanent board damage** |
| Confusing **Physical pin numbers** with **BCM GPIO numbers** | Connecting a wire to Physical Pin 17 (`3.3V`) instead of `GPIO17` (Pin 11) can short power straight to GND |
| Flashing the wrong drive in Raspberry Pi Imager | Permanently wipes a USB drive or external disk |
