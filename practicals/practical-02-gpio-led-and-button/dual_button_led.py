import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)

GPIO.setup(19, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(16, GPIO.IN, pull_up_down=GPIO.PUD_UP)

GPIO.setup(20, GPIO.OUT)
GPIO.setup(21, GPIO.OUT)

try:
    while True:
        GPIO.output(20, 1 if GPIO.input(19) == 0 else 0)
        GPIO.output(21, 1 if GPIO.input(16) == 0 else 0)
        time.sleep(0.05)
except KeyboardInterrupt:
    print("Program Stopped")
finally:
    GPIO.cleanup()
