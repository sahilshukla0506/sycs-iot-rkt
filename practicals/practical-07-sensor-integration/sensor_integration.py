import time
import RPi.GPIO as GPIO
import Adafruit_DHT
import spidev

# GPIO setup
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

LED_PIN = 17
DHT_PIN = 4
TEMP_THRESHOLD = 30

GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.output(LED_PIN, GPIO.LOW)

# DHT11 setup
DHT_SENSOR = Adafruit_DHT.DHT11

# SPI setup for MCP3008
spi = spidev.SpiDev()
spi.open(0, 0)
spi.max_speed_hz = 1350000


def read_adc(channel):
    adc = spi.xfer2([1, (8 + channel) << 4, 0])
    data = ((adc[1] & 3) << 8) + adc[2]
    return data


try:
    while True:
        # Read DHT11
        humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)

        # Read LDR (CH0) and Gas Sensor (CH1) through MCP3008
        ldr_value = read_adc(0)
        gas_value = read_adc(1)

        # Display values on terminal
        print("------ Sensor Readings ------")
        if humidity is not None and temperature is not None:
            print(f"Temperature: {temperature}°C")
            print(f"Humidity   : {humidity}%")
        else:
            print("Failed to retrieve DHT11 data")

        print(f"LDR Value  : {ldr_value}")
        print(f"Gas Value  : {gas_value}")

        # Trigger LED based on temperature threshold
        if temperature is not None and temperature > TEMP_THRESHOLD:
            GPIO.output(LED_PIN, GPIO.HIGH)
            print("Action     : LED ON (Temperature above threshold)")
        else:
            GPIO.output(LED_PIN, GPIO.LOW)
            print("Action     : LED OFF")

        print("-----------------------------\n")
        time.sleep(2)
except KeyboardInterrupt:
    print("Program stopped by user")
finally:
    GPIO.output(LED_PIN, GPIO.LOW)
    GPIO.cleanup()
    spi.close()
