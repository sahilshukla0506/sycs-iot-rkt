import RPi.GPIO as GPIO
import time

BUTTON = 19
LED = 20

GPIO.setmode(GPIO.BCM)
GPIO.setup(BUTTON, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(LED, GPIO.OUT)

led_state = False
last_button_state = 1

try:
    while True:
        current_state = GPIO.input(BUTTON)

        # Detect falling edge (HIGH -> LOW press)
        if last_button_state == 1 and current_state == 0:
            led_state = not led_state
            GPIO.output(LED, led_state)
            time.sleep(0.2)  # debounce

        last_button_state = current_state
        time.sleep(0.01)
except KeyboardInterrupt:
    print("Program Stopped")
finally:
    GPIO.cleanup()
