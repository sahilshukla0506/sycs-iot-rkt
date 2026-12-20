import RPi.GPIO as GPIO
import time

LED_PIN = 20
BUTTON_PIN = 16

GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)

led_state = False

print("Press button to toggle LED... Press Ctrl+C to stop")

try:
    while True:
        button = GPIO.input(BUTTON_PIN)
        if button == 0:  # Button pressed (active LOW)
            led_state = not led_state
            GPIO.output(LED_PIN, led_state)
            print("LED State:", led_state)
            time.sleep(0.3)  # Debounce delay
        time.sleep(0.01)
except KeyboardInterrupt:
    print("Program Stopped")
finally:
    GPIO.cleanup()
