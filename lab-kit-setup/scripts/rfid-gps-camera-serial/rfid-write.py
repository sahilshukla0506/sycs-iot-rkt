import RPi.GPIO as GPIO
from mfrc522 import SimpleMFRC522
reader =SimpleMFRC522()
try:
    text=input("Please Enter New Data :")
    print("place card")
    reader.write(text)
    print("written")
    
finally:
    GPIO.cleanup()