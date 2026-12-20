import Adafruit_DHT
import time
import requests

# Sensor setup
sensor = Adafruit_DHT.DHT11
pin = 4

# Replace with your Raspberry Pi IP address if running from another device
node_red_url = "http://127.0.0.1:1880/temperature"

try:
    while True:
        humidity, temperature = Adafruit_DHT.read_retry(sensor, pin)

        if temperature is not None:
            print("Temperature = {}°C".format(temperature))
            try:
                requests.post(node_red_url, json={"temperature": temperature}, timeout=5)
            except Exception as e:
                print("Error sending data:", e)
        else:
            print("Failed to read sensor data")

        time.sleep(5)
except KeyboardInterrupt:
    print("Program stopped by user")
