# Raspberry Pi IoT Lab Kit — Setup, Pinouts, Scripts & Disk Copy Guide

Complete setup guide, hardware photos, deduplicated Python scripts, reference books, and SD card backup/cloning instructions for the **R. K. Talreja College SYCS / TYIT IoT Trainer Kit** (University of Mumbai syllabus, **Microbyte Solutions** carrier PCB family).

---

## 1. Kit Photos & Hardware Map

### New 2026 Carrier PCB (`photos/new-kit-carrier-pcb-2026.jpg`)
![New 2026 IoT Kit Carrier PCB](photos/new-kit-carrier-pcb-2026.jpg)

Key onboard sections visible on the green **40-pin FC-40P carrier PCB**:
- **DC Barrel Jack (top-right)** + voltage regulator w/ heatsink & filter capacitors + power indicator LED
- **FC-40P 40-pin Ribbon Header (right edge)** — connects straight to the Raspberry Pi GPIO header
- **DIP-16 Darlington Driver Socket (`ULN2003`)** — drives the 28BYJ-48 stepper motor via the white 5-pin JST header
- **4 × Red LEDs (`LED1–LED4`)** with series resistors + **2 × tactile push buttons (`S1`, `S2`)** + **2 × status LEDs (`D1`, `D2`)**
- **Unpopulated relay footprints (`K1`, `K2` — G5L)** & **unpopulated `LD1117` (`IC2`) regulator**
- **Jumper headers (`JP2`, `JP3`, `JP11`, `JP15`, `JP16`, `JP19`, `JP22`, etc.)** patched with jumper wires to external sensors/modules

### Full Wooden Briefcase Kit Layout (`photos/full-iot-kit-layout.jpg`)
![Full Wooden Briefcase IoT Kit](photos/full-iot-kit-layout.jpg)

| Module | Location in Photo | Interface |
| :--- | :--- | :--- |
| Raspberry Pi (in black case) | Top center | 40-pin FC-40P ribbon cable |
| GPS Module + Ceramic Patch Antenna | Top left | USB-TTL (`/dev/ttyUSB0`, 9600 baud) |
| EM-18 RFID Reader + Card | Upper left / right | Serial / UART |
| R305 / R307 Fingerprint Sensor | Right edge | USB-TTL serial |
| 4-Digit TM1637 7-Segment Display | Left edge | Digital 2-wire CLK/DIO |
| MAX7219 8×8 LED Matrix | Bottom left | SPI0 (`CE0`) |
| ADS1115 16-bit I2C ADC (blue PCB) | Center bottom | I2C (`0x48`) |
| ULN2003 + 28BYJ-48 Stepper Motor | Bottom right | `GPIO17, 18, 22, 23` |
| Single-Channel Relay Module | Bottom right corner | Digital GPIO |
| 4 LEDs + 2 Push Buttons + DB9 (MAX232) | Carrier PCB | GPIO / RS-232 |

### Live GPS Test & Breadboard Wiring Reference
| Live GPS NMEA Stream | Breadboard Close-Up | MQ-2 Gas Sensor Wiring |
| :---: | :---: | :---: |
| ![Live GPS Output](photos/kit-gps-live-output.jpg) | ![Breadboard Wiring](photos/kit-breadboard-wiring.jpg) | ![MQ-2 Wiring](photos/mq2-sensor-wiring.webp) |

---

## 2. Verified GPIO Pinout Table *(Extracted Directly from Kit Scripts)*

| Component / Sensor | Script | BCM Pin / Bus | Notes |
| :--- | :--- | :--- | :--- |
| **LDR Module (Digital)** | `scripts/newkit/ldr.py` | `GPIO25` | `0` = bright (`No Dark detected`), `1` = dark |
| **MQ-2 Gas Sensor (Digital)** | `scripts/newkit/mq2.py` | `GPIO6` | `0` = gas detected (active LOW) |
| **DHT11 Temp & Humidity** | `scripts/sensors-and-adc/dht11.py` | `GPIO5` (`board.D5`) | Uses `adafruit_dht` |
| **4 × LEDs** | `scripts/led-and-buttons/gpio17blink.py` | `GPIO17, 18, 22, 23` | Active HIGH output |
| **PWM LED** | `scripts/led-and-buttons/pwm-led20.py` | `GPIO20` | 500 Hz duty cycle sweep |
| **Push Button** | `scripts/led-and-buttons/buttonzero16.py` | `GPIO16` | `gpiozero.Button(16)` |
| **Visitor Counter** | `scripts/led-and-buttons/visitor1cnt.py` | Input `GPIO16` → LEDs `17, 18, 22, 23` | Counts button/sensor triggers |
| **Home Automation Relay / Switch** | `scripts/cloud-and-web/homeautomationledRelay.py` | LEDs/Relay `GPIO20, 21`, Switch `GPIO19` | Bottle/Flask-style web control |
| **28BYJ-48 Stepper Motor** | `scripts/newkit/steppernew.py`, `ssmulti.py` | `GPIO17, 18, 22, 23` | Half-step sequence (`4096` steps = 360°) |
| **MAX7219 8×8 LED Matrix (×4)** | `scripts/newkit/max7219-matrix.py` | `SPI0, CE0` (`port=0, device=0`) | `luma.led_matrix`, `cascaded=4` |
| **I2C 16×2 LCD** | `scripts/displays-and-motors/RPi_I2C_driver.py` | `I2C1` (`0x27` or `0x3F`) | Verify with `i2cdetect -y 1` |
| **PCF8591 ADC** | `scripts/sensors-and-adc/adc8591.py` | `I2C1` (`0x48`) | Fixed `Button`/`KeyboardInterrupt` typos |
| **MCP3008 8-Ch ADC** | `scripts/sensors-and-adc/adcmcp3008.py` | `SPI0` (`ch 0–7`) | `gpiozero.MCP3008` |
| **GPS Module** | `scripts/rfid-gps-camera-serial/gps2024.py` | `/dev/ttyUSB0` (`9600` baud) | Reads `$GPRMC` via `pynmea2` |
| **MFRC522 RFID Reader** | `scripts/rfid-gps-camera-serial/rfid-read.py` | `SPI0` | Uses `mfrc522.SimpleMFRC522` |

---

## 3. How to Configure a Fresh Raspberry Pi

### Step 1 — Flash Raspberry Pi OS
1. Install **Raspberry Pi Imager** on macOS/Windows/Linux.
2. Choose **Raspberry Pi OS (64-bit)** (or Legacy Bullseye if your lab uses older `picamera` / Python 2 scripts).
3. In OS Customisation (gear icon), set hostname, username/password, Wi-Fi, locale (`Asia/Kolkata`), and **enable SSH**.

### Step 2 — Enable Hardware Interfaces (`raspi-config`)
```bash
sudo raspi-config
```
Under **Interface Options**, enable:
- **I2C** *(for LCD 16×2, PCF8591, ADS1115, MPU6050)*
- **SPI** *(for MAX7219 8×8 Matrix, MCP3008, MFRC522 RFID)*
- **Serial Port** *(login shell over serial = **No**, serial hardware = **Yes**)*
- **Camera** *(Legacy only — Bookworm/Trixie uses `libcamera` / `picamera2`)*

Reboot, then verify I2C & SPI devices:
```bash
sudo apt update && sudo apt install -y i2c-tools python3-venv python3-pip libgpiod2
i2cdetect -y 1          # Expect 0x27/0x3f (LCD) or 0x48 (PCF8591/ADS1115)
ls /dev/spidev*         # Expect /dev/spidev0.0  /dev/spidev0.1
ls /dev/ttyUSB*         # Expect /dev/ttyUSB0 when GPS/USB-TTL is plugged in
```

### Step 3 — Install Python Libraries (Bookworm / Trixie `venv`)
```bash
python3 -m venv ~/iot-venv
source ~/iot-venv/bin/activate
pip install --upgrade pip
pip install gpiozero RPi.GPIO luma.led_matrix smbus2 spidev mfrc522 \
            pyserial pynmea2 requests adafruit-circuitpython-dht
```

---

## 4. What to Know Before Powering On (Safety Checklist)

1. **Raspberry Pi GPIO pins are strictly 3.3V** — feeding 5V directly into any GPIO pin can permanently damage the SoC.
2. **Double-check FC-40P ribbon cable orientation** (red stripe = **Pin 1** on **both** the Pi header and the green carrier PCB) before powering on.
3. **Never power the stepper motor or relays directly from GPIO** — always route through the onboard `ULN2003` driver / relay module with a **common `GND`**.
4. **Always run `sudo shutdown -h now`** before unplugging power so the microSD card filesystem doesn't corrupt.
5. **ThingSpeak API Key note:** Per project request, the original ThingSpeak lab scripts retain their embedded lab key. For your own student submissions, **create a free ThingSpeak channel** and replace the key with your own Write API Key (or `os.environ["THINGSPEAK_API_KEY"]`) so you don't overwrite the shared lab feed.
6. **Python 2 vs Python 3 note:** `scripts/displays-and-motors/stepper.py` uses Python 2-style `Seq1 = range(0, 4); Seq1[0] = ...`. On Python 3, use `scripts/newkit/steppernew.py` or wrap `list(range(0, 4))`.

---

## 5. How to Execute Scripts

```bash
source ~/iot-venv/bin/activate
cd ~/sycs-iot-rkt/lab-kit-setup/scripts

# Quick smoke tests
python3 newkit/ldr.py
python3 newkit/mq2.py
python3 newkit/max7219-matrix.py
python3 newkit/steppernew.py
python3 sensors-and-adc/dht11.py
python3 rfid-gps-camera-serial/gps2024.py
```

Press **`Ctrl + C`** to stop infinite loops cleanly.

---

## 6. Raspberry Pi SD Card Disk Copy (Backup & Clone Guide)

> **IMPORTANT FINDING:** The two image files found in the local `NEWKIT` backup — `RaspberryPi_Backup.img` (**0 bytes**) and `RaspberryPi_Backup_2.img` (**0 bytes**) — are **empty stub files**, NOT usable Raspberry Pi OS images. Do **not** rely on them for recovery!

Follow the steps below using a **real, working college lab microSD card** to create a verified backup/clone:

### Option A — macOS (Terminal `dd`, fast & verified)
```bash
# 1. Plug in the working microSD card and identify its disk number (e.g. /dev/disk4)
diskutil list

# 2. Unmount (DO NOT eject!)
diskutil unmountDisk /dev/disk4

# 3. Create compressed backup image (use rdisk for ~5x faster copy)
sudo dd if=/dev/rdisk4 bs=4m status=progress | gzip > ~/Desktop/rpi_iot_kit_backup.img.gz

# 4. Restore onto a blank microSD card (same or larger capacity!)
diskutil unmountDisk /dev/disk5
gunzip -c ~/Desktop/rpi_iot_kit_backup.img.gz | sudo dd of=/dev/rdisk5 bs=4m status=progress
diskutil eject /dev/disk5
```

### Option B — Windows (GUI, Safest)
- **Backup:** Use **Win32 Disk Imager** → select SD card drive letter → click **Read** to save `rpi_iot_kit_backup.img`.
- **Restore / Clone:** Open **Raspberry Pi Imager** → **Choose OS → Use custom** → pick the `.img` (or `.img.gz`) → pick the target SD card → **Write**.

### Option C — Linux / Direct from Pi (Pi-to-USB)
- On Raspberry Pi Desktop: **Accessories → SD Card Copier** clones the live running SD card cleanly onto a USB card reader with automatic partition resizing!

---

## 7. Typo Fixes & Duplicate Resolution Log

### Code Typos Fixed
| File | Original | Fixed |
| :--- | :--- | :--- |
| `scripts/sensors-and-adc/adc8591.py` | `button= Botton(16)` | `button= Button(16)` |
| `scripts/sensors-and-adc/adc8591.py` | `except KeyboardIterrupt:` | `except KeyboardInterrupt:` |
| `scripts/newkit/ldr.py` | `# Initialize ldr sensor on GPI25` | `# Initialize LDR sensor on GPIO25` |

### Duplicates Consolidated (Best Copy Kept)
| Script / File | Kept Copy | Reason |
| :--- | :--- | :--- |
| `000-rpi-beginners-guide-digital.pdf` | Root copy | Skipped exact MD5 duplicate in `Bookshelf/` |
| `RPi_I2C_driver.py` | `LCD16x2/` | Keeps `#ADDRESS = 0x3f` alternate address comment |
| `ldr.py` | `NEWKIT/` | Correct LDR comment (`Desktop/NEWKIT/` had copy-pasted MQ-2 comment) |
| `max7219-matrix.py` | `NEWKIT/` | Newest Dec 2025 copy with full `"Hello", "IOT", "World!"` words |
| `pwm-led20.py` | Root copy | Newer Jul 2024 copy, cleaner formatting |
| `serialTXRX.py` | Root copy | Newer Sep 2022 copy with TX comment |
| `stepper.py` | Root copy | Newer Jul 2024 copy, clean indentation |
| `stepper1.py` | `Desktop/stdprog2024/` | Newer Jul 2024 copy with blocking `input()` commented out |
| `visitor1cnt.py` | `Desktop/stdprog2024/` | Newer Jul 2024 copy driving all 4 LEDs (`17, 18, 22, 23`) |
| `thinkspeakiot-tweetnew.py` | Root copy | Uses `requests.post()` (Python 3 compatible) |

### Intentionally Excluded
- Private bank spreadsheet & screenshot (`Documents/bmw-bnk.ods`, `2023-02-01-184436_1024x768_scrot.png`)
- Vendor delivery challan (`mgmdeliverychallan.docx` / `.pdf`)
- 2018 workshop photo collages (`Bsc-RPI-kits/1.jpg`, `2.jpg`)
- 0-byte stub images (`RaspberryPi_Backup.img`, `RaspberryPi_Backup_2.img`)
- ~12,500+ library/build/venv files (`opencv/`, `opencv_contrib/`, `dht11/`, `max7219/`, `Adafruit_*`, `pyfingerprint/`, `python-rpicook/`, `.pyc`, `.zip` copies)

---

## 8. Reference Books (`books/`)

| File | Size |
| :--- | ---: |
| [`000-rpi-beginners-guide-digital.pdf`](books/000-rpi-beginners-guide-digital.pdf) | 24.0 MB |
| [`raspberry-pi-cookbook.pdf`](books/raspberry-pi-cookbook.pdf) | 13.0 MB |
| [`pythonbook-cs.pdf`](books/pythonbook-cs.pdf) | 9.5 MB |
| [`gpiozero-readthedocs-stable.pdf`](books/gpiozero-readthedocs-stable.pdf) | 3.4 MB |
| [`the-making-of-raspberry.docx`](books/the-making-of-raspberry.docx) | 1.0 MB |

---

## 9. Script Folder Index (`scripts/`)

- **`newkit/`** — Latest kit scripts (`ldr.py`, `mq2.py`, `max7219-matrix.py`, `steppernew.py`)
- **`led-and-buttons/`** — 15 GPIO LED, PWM, bar-graph, button & visitor-counter scripts
- **`sensors-and-adc/`** — DHT11, PCF8591, MCP3008, ADS1x15 oscilloscope & CPU temp
- **`displays-and-motors/`** — I2C LCD 16×2, TM1637 4-digit 7-seg & stepper scripts
- **`rfid-gps-camera-serial/`** — MFRC522 RFID, GPS (`pynmea2`), Pi Camera & UART serial
- **`cloud-and-web/`** — Web relay/LED server & ThingSpeak IoT cloud scripts
