from gpiozero import LEDBoard
from time import sleep
from signal import pause
leds = LEDBoard(23,22,18,17)
leds.off()
sleep(1)
leds.on()
sleep(1)
leds.value = (1, 1, 1, 0)
sleep(1)
leds.value = (1, 1, 0, 1)
sleep(1)
leds.value = (1, 0, 1, 1)
sleep(1)
leds.value = (0, 1, 1, 1)
sleep(1)
leds.blink()
pause()
