from PCF8591 import PCF8591

import PCF8591 as ADC

import time

from gpiozero import Button

ADC.setup(0x48)

button= Button(16)

try:
    while True:
        print("x:",ADC.read(0))
        print("y:",ADC.read(1))
        print("sw:",button.is_active)
        time.sleep(0.2)
except KeyboardInterrupt:
        print("Exit")
        
        