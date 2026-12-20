import RPi.GPIO as GPIO
import time

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

pins = [17, 18, 27, 22]  # IN1/A1, IN2/A2, IN3/B1, IN4/B2

for p in pins:
    GPIO.setup(p, GPIO.OUT)
    GPIO.output(p, 0)

# Full-step sequence (reverse list to rotate in opposite direction)
sequence = [
    [1, 0, 1, 0],
    [1, 0, 0, 1],
    [0, 1, 0, 1],
    [0, 1, 1, 0],
]

delay = 0.005  # Decrease slightly for faster speed; increase for slower speed

try:
    print("Stepper motor running... Press Ctrl+C to stop")
    while True:
        for step in sequence:
            for i in range(4):
                GPIO.output(pins[i], step[i])
            time.sleep(delay)
except KeyboardInterrupt:
    print("Program Stopped")
finally:
    for p in pins:
        GPIO.output(p, 0)
    GPIO.cleanup()
