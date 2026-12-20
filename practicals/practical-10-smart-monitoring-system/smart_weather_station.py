import os
import time
from datetime import datetime
import Adafruit_DHT
import RPi.GPIO as GPIO
import requests

# GPIO setup
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

LED_PIN = 17
FAN_PIN = 27
DHT_PIN = 4
TEMP_THRESHOLD = 30

GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.setup(FAN_PIN, GPIO.OUT)
GPIO.output(LED_PIN, GPIO.LOW)
GPIO.output(FAN_PIN, GPIO.LOW)

# DHT11 setup
DHT_SENSOR = Adafruit_DHT.DHT11

# ThingSpeak details (set env var THINGSPEAK_API_KEY or replace locally; do NOT commit real keys)
API_KEY = os.environ.get("THINGSPEAK_API_KEY", "YOUR_THINGSPEAK_WRITE_API_KEY")
URL = "https://api.thingspeak.com/update"

try:
    while True:
        humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)

        if humidity is not None and temperature is not None:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print("Temperature:", temperature, "°C")
            print("Humidity   :", humidity, "%")
            print("Timestamp  :", current_time)

            # Actuator control
            if temperature > TEMP_THRESHOLD:
                GPIO.output(LED_PIN, GPIO.HIGH)
                GPIO.output(FAN_PIN, GPIO.HIGH)
                print("Alert      : LED ON, FAN ON")
            else:
                GPIO.output(LED_PIN, GPIO.LOW)
                GPIO.output(FAN_PIN, GPIO.LOW)
                print("Alert      : LED OFF, FAN OFF")

            # Send data to cloud
            payload = {
                "api_key": API_KEY,
                "field1": temperature,
                "field2": humidity,
                "field3": current_time,
            }

            try:
                response = requests.get(URL, params=payload, timeout=10)
                if response.status_code == 200 and response.text.strip() != "0":
                    print("Cloud Upload: Successful")
                else:
                    print("Cloud Upload: Failed (status:", response.status_code, "body:", response.text, ")")
            except Exception as e:
                print("Cloud Upload Error:", e)

            print("-------------------------------")
        else:
            print("Failed to read data from DHT11 sensor")

        time.sleep(20)
except KeyboardInterrupt:
    print("Program stopped by user")
finally:
    GPIO.output(LED_PIN, GPIO.LOW)
    GPIO.output(FAN_PIN, GPIO.LOW)
    GPIO.cleanup()
