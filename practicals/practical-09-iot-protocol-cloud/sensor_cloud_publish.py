import os
import time
from datetime import datetime
import Adafruit_DHT
import requests

# Sensor setup
sensor = Adafruit_DHT.DHT11
gpio_pin = 4

# ThingSpeak Write API Key (set env var THINGSPEAK_API_KEY or replace locally; do NOT commit real keys)
API_KEY = os.environ.get("THINGSPEAK_API_KEY", "YOUR_THINGSPEAK_WRITE_API_KEY")

# ThingSpeak update URL
URL = "https://api.thingspeak.com/update"

try:
    while True:
        humidity, temperature = Adafruit_DHT.read_retry(sensor, gpio_pin)

        if humidity is not None and temperature is not None:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            payload = {
                "api_key": API_KEY,
                "field1": temperature,
                "field2": humidity,
                "field3": current_time,
            }

            try:
                response = requests.get(URL, params=payload, timeout=10)
                if response.status_code == 200 and response.text.strip() != "0":
                    print("Data sent successfully")
                    print("Temperature:", temperature, "°C")
                    print("Humidity   :", humidity, "%")
                    print("Timestamp  :", current_time)
                    print("-----------------------------")
                else:
                    print("Failed to send data (status:", response.status_code, "body:", response.text, ")")
            except Exception as e:
                print("Network error:", e)
        else:
            print("Sensor reading failed. Try again.")

        time.sleep(20)  # ThingSpeak free tier requires >15s between updates
except KeyboardInterrupt:
    print("Program stopped by user")
