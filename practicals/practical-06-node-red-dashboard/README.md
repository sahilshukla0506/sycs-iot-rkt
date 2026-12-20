# Practical 6: Node-RED for IoT Dashboard

> **Source handout:** [`iot-practical-06.pdf`](iot-practical-06.pdf)

## Aim
To install and configure **Node-RED** on Raspberry Pi and create a browser-based IoT dashboard to control an LED (`GPIO17`) and display temperature readings from a `DHT11` sensor (`GPIO4`).

## Files in This Practical
| File | Description |
| :--- | :--- |
| [`temperature_sender.py`](temperature_sender.py) | Reads `DHT11` on `GPIO4` and POSTs JSON `{"temperature": ...}` to Node-RED HTTP endpoint `/temperature` |

## Components Required
- Raspberry Pi with Raspberry Pi OS + internet/LAN access
- LED + **220Ω resistor**
- `DHT11` temperature/humidity sensor *(+ 10kΩ pull-up resistor if using bare 4-pin sensor instead of 3-pin module)*
- Breadboard and jumper wires

## GPIO Connection Table (`GPIO.BCM`)

| Component | Pin | Raspberry Pi Pin (BCM) | Physical Pin | Notes |
| :--- | :--- | :---: | :---: | :--- |
| LED | Anode (`+`) | `GPIO17` | Pin 11 | In series with **220Ω resistor** |
| LED | Cathode (`-`) | `GND` | Pin 9 | Common ground |
| `DHT11` | `VCC` | `3.3V` | Pin 1 | Use **3.3V** (safe for Pi GPIO!) |
| `DHT11` | `DATA` | `GPIO4` | Pin 7 | 10kΩ pull-up between `VCC` and `DATA` |
| `DHT11` | `GND` | `GND` | Pin 6 | Ground |

## Circuit Diagram

```mermaid
flowchart LR
    G17["RPi GPIO17 (Pin 11)"] --> R220["220Ω Resistor"] --> LED["LED"] --> GND1["RPi GND (Pin 9)"]
    P33["RPi 3.3V (Pin 1)"] --> DVCC["DHT11 VCC"]
    P33 --> RP["10kΩ Pull-up"] --> G4["RPi GPIO4 (Pin 7)"]
    DDATA["DHT11 DATA"] --> G4
    DGND["DHT11 GND"] --> GND2["RPi GND (Pin 6)"]
```

## Step-by-Step Procedure
1. Power OFF the Pi and wire the LED (`GPIO17` + 220Ω) and `DHT11` (`3.3V`, `GPIO4`, `GND`).
2. Boot the Pi and install/update Node-RED:
   ```bash
   sudo apt update && sudo apt upgrade -y
   bash <(curl -sL https://raw.githubusercontent.com/node-red/linux-installers/master/deb/update-nodejs-and-nodered)
   sudo systemctl start nodered
   ```
3. Open Node-RED editor at `http://<RaspberryPi_IP>:1880`.
4. Menu → **Manage Palette** → **Install** → search `node-red-dashboard` *(and ensure `node-red-node-pi-gpio` is installed)*.
5. Build two flows:
   - **LED Control:** `ui_switch` (dashboard switch) → `rpi-gpio out` (set to `GPIO17`).
   - **Temperature Display:** `http in` (**POST** `/temperature`) → `function` (`msg.payload = msg.payload.temperature; return msg;`) → `ui_gauge` or `ui_text` *(plus connect `http response` node returning `200 OK`)*.
6. Click **Deploy**, then open the dashboard at `http://<RaspberryPi_IP>:1880/ui`.
7. Install Python dependencies and run `temperature_sender.py`:
   ```bash
   pip3 install Adafruit_DHT requests
   python3 temperature_sender.py
   ```

## Common Mistakes & Real-Device Consequences

| Mistake | Real-Device Consequence |
| :--- | :--- |
| **Powering a bare DHT11 at `5V` without level shifting `DATA`** | `DATA` pulls up to 5V → **permanently damages Raspberry Pi `GPIO4` (3.3V max!)** |
| **Omitting the 220Ω resistor on the LED** | Overcurrent burns out the LED and risks damaging `GPIO17` |
| Missing `10kΩ` pull-up resistor on a bare 4-pin DHT11 | Always returns `None` / "Failed to read sensor data" |
| Setting Node-RED `http in` node to **GET** instead of **POST** | `requests.post(...)` receives `404 Not Found` and gauge never updates |
| Forgetting the `http response` node on the `/temperature` flow | Python script hangs waiting for HTTP response until timeout |
| Forgetting to click **Deploy** in Node-RED | Changes never take effect on `/ui` |
