# Practical 9: IoT Protocol — Send Sensor Data Online (ThingSpeak)

> **Source handout:** [`iot-practical-09.pdf`](iot-practical-09.pdf)

## Aim
To read temperature and humidity from a `DHT11` sensor on Raspberry Pi and publish the readings with timestamps to **ThingSpeak** over **HTTP**.

## Files in This Practical
| File | Description |
| :--- | :--- |
| [`sensor_cloud_publish.py`](sensor_cloud_publish.py) | Publishes `field1` (temperature), `field2` (humidity), and `field3` (timestamp) to ThingSpeak every 20 seconds |

## Components Required
- Raspberry Pi with active **internet connection**
- `DHT11` temperature & humidity sensor *(+ 10kΩ pull-up resistor if bare 4-pin sensor)*
- Breadboard and jumper wires
- Free **ThingSpeak** account (`https://thingspeak.com`)

## GPIO Connection Table (`GPIO.BCM`)

| Component | Pin | Raspberry Pi Pin (BCM) | Physical Pin |
| :--- | :--- | :---: | :---: |
| `DHT11` | `VCC` | `3.3V` | Pin 1 |
| `DHT11` | `GND` | `GND` | Pin 6 |
| `DHT11` | `DATA` | `GPIO4` | Pin 7 |
| Pull-up resistor (`10kΩ`) | Across | `DHT11 VCC` ↔ `DHT11 DATA` | — |

## Circuit & Data Flow Diagram

```mermaid
flowchart LR
    DHT["DHT11 Sensor (3.3V, GND, GPIO4)"] --> PI["Raspberry Pi (Python)"]
    PI -- "HTTP GET every 20s" --> TS["ThingSpeak Cloud API"]
    TS --> DASH["Live Charts & Timestamps"]
```

## Step-by-Step Procedure
1. Power OFF the Pi and connect `DHT11` to `3.3V`, `GPIO4`, and `GND`.
2. Sign in to **ThingSpeak** → **Channels** → **New Channel**.
3. Enable 3 fields:
   - `Field 1`: Temperature
   - `Field 2`: Humidity
   - `Field 3`: Timestamp
4. Open the **API Keys** tab and copy your **Write API Key**.
5. Install required Python libraries:
   ```bash
   pip3 install Adafruit_DHT requests
   ```
6. Set your key safely via environment variable (or edit locally — **never push a real API key to a public GitHub repo!**):
   ```bash
   export THINGSPEAK_API_KEY="YOUR_WRITE_API_KEY"
   python3 sensor_cloud_publish.py
   ```
7. Refresh your ThingSpeak channel page to see plotted graphs and timestamps.

## Common Mistakes & Real-Device Consequences

| Mistake | Real-Device Consequence |
| :--- | :--- |
| **Committing a real ThingSpeak Write API Key to a public GitHub repo** | Anyone on the internet can inject fake sensor data or exhaust your channel quota |
| **Sending requests faster than every 15 seconds** | ThingSpeak free tier silently **rejects/drops updates** (returns body `0` even with HTTP `200`!) |
| Powering a bare `DHT11` from `5V` | Sends 5V on `DATA` line → **damages Raspberry Pi `GPIO4`** |
| No `timeout=` or error handling on `requests.get()` | When Wi-Fi drops, a real IoT node **hangs forever or crashes** instead of retrying |
| Checking only `status_code == 200` without checking `response.text != "0"` | Reports "Data sent successfully" even when ThingSpeak rate-limited or rejected a bad API key |
