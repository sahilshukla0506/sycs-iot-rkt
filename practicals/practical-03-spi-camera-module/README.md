# Practical 3: Camera Module Integration (Pi Camera / CSI)

> **Source handout:** [`iot-practical-03.pdf`](iot-practical-03.pdf)
> *(Note: The syllabus titles this "SPI Interface – Camera Module Integration", and the lab handout uses the official Raspberry Pi Camera Module connected via the **15-pin CSI ribbon port**, not the 40-pin GPIO/SPI header.)*

## Aim
To interface a Raspberry Pi Camera Module with Raspberry Pi and write Python scripts to capture a still image and record a short video.

## Files in This Practical
| File | Description |
| :--- | :--- |
| [`camera_image.py`](camera_image.py) | Captures a 1024×768 JPEG to `/home/pi/Desktop/pic1.jpg` *(fixed `time.sleep` → `sleep`)* |
| [`camera_video.py`](camera_video.py) | Records a 10-second 640×480 H.264 video to `/home/pi/Desktop/rec.h264` |

## Components Required
- Raspberry Pi (3B+ / 4 / 5)
- Raspberry Pi Camera Module (e.g., V1.3 5 MP) + 15-pin CSI ribbon cable *(Pi 5 needs a 22-pin to 15-pin CSI adapter cable)*
- Official power adapter, microSD card, monitor, keyboard & mouse

## Interface Connection Table

| Camera Module | Raspberry Pi Port | Orientation |
| :--- | :--- | :--- |
| 15-pin FFC ribbon cable | **CSI Camera Port** *(between HDMI and audio jack on Pi 3/4 — NOT the DSI display port!)* | Blue backing faces Ethernet/USB ports; exposed **silver contacts face HDMI/board contacts** |

## Connection Diagram

```mermaid
flowchart LR
    CAM["Pi Camera Module (V1.3 / V2)"] -- "15-pin CSI Ribbon Cable (silver pins to contacts)" --> CSI["RPi CSI Camera Port"]
```

## Step-by-Step Procedure
1. **Shut down and unplug power completely** before touching the ribbon cable.
2. Gently lift the black/tan plastic locking clip on the **CSI Camera port**.
3. Slide the ribbon cable straight in with the metal contacts facing the port contacts, then press the locking clip back down evenly.
4. Power ON the Raspberry Pi.
5. Enable the camera (on legacy Bullseye/Buster OS):
   ```bash
   sudo raspi-config
   # Interfacing Options -> Camera -> Enable -> Reboot
   ```
   Install library:
   ```bash
   sudo apt-get update
   sudo apt-get install python3-picamera
   ```
   *(On newer Raspberry Pi OS Bookworm+, use `picamera2` / `rpicam-still` instead of legacy `picamera`.)*
6. Run:
   ```bash
   python3 camera_image.py
   python3 camera_video.py
   ```

## Common Mistakes & Real-Device Consequences

| Mistake | Real-Device Consequence |
| :--- | :--- |
| **Hot-plugging/unplugging the camera cable while Pi is powered ON** | Can create voltage spikes across 3.3V/I2C lines → **permanently fries the camera module or CSI interface** |
| **Inserting the ribbon cable backwards or into the DSI Display port** | Camera not detected; reversed power/GND rails on some cables can overheat/damage the camera |
| Forcing the ribbon clip or creasing/bending the cable sharply | Cracks the fragile locking tab or breaks internal copper traces inside the FFC cable |
| Calling `time.sleep(5)` after `from time import sleep` *(bug in original handout)* | Throws `NameError: name 'time' is not defined` (already fixed in `camera_image.py`) |
| Not calling `camera.close()` after recording | Leaves the camera hardware locked so subsequent scripts fail with `MMALOutOfResources` |
| Running legacy `picamera` on Raspberry Pi OS Bookworm / Pi 5 | Fails to import or detect camera — newer OS versions require `picamera2` / `libcamera` |
