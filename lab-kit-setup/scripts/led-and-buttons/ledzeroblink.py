 

# import gpiozero
# button = gpiozero.Button(16)
from gpiozero import LED
from time import sleep
red = LED(20)
while True:
    red.on()
    sleep(1)
    red.off()
    sleep(1)
