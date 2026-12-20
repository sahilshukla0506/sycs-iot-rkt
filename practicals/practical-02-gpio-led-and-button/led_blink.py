import RPi.GPIO as GPIO
import time

LED_PIN = 20

GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)

print("LED Blinking Started... Press Ctrl+C to stop")

try:
    while True:
        GPIO.output(LED_PIN, 1)  # LED ON
        time.sleep(0.5)
        GPIO.output(LED_PIN, 0)  # LED OFF
        time.sleep(0.5)
except KeyboardInterrupt:
    print("Program Stopped")
finally:
    GPIO.cleanup()
