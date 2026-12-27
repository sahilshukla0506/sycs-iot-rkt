from gpiozero import DigitalInputDevice
import time

# Initialize LDR sensor on GPIO25
ldr = DigitalInputDevice(25)

while True:
   # Detect  (LOW signal indicates Dark)
   if ldr.value == 0:
      print("No Dark detected!")
   else:
      print("Dark detected.")

   # Delay between readings
   time.sleep(1)
