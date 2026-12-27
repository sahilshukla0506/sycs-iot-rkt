import RPi.GPIO as GPIO
import time
GPIO.setmode(GPIO.BCM)
GPIO.setup(16,GPIO.IN)
GPIO.setup(17,GPIO.OUT)
GPIO.setup(18,GPIO.OUT)
GPIO.setup(22,GPIO.OUT)
GPIO.setup(23,GPIO.OUT)
cnt=0
GPIO.output(17,0)
GPIO.output(18,0)
GPIO.output(22,0)
GPIO.output(23,0)
while True:
    reading = GPIO.input(16)
    reading=0
    if reading == 0:
        print ("Visitor Entered ")
        cnt=cnt+1
        time.sleep(1)
    if (cnt==1):
        GPIO.output(17,0)
        GPIO.output(18,0)
        GPIO.output(22,0)
        GPIO.output(23,1)
    if (cnt==2):
        GPIO.output(17,0)
        GPIO.output(18,0)
        GPIO.output(22,1)
        GPIO.output(23,0)   
    if (cnt==3):
        GPIO.output(17,0)
        GPIO.output(18,0)
        GPIO.output(22,1)
        GPIO.output(23,1)	
    if (cnt==4):
        GPIO.output(17,0)
        GPIO.output(18,1)
        GPIO.output(22,0)
        GPIO.output(23,0)
    if (cnt==5):
        GPIO.output(17,0)
        GPIO.output(18,1)
        GPIO.output(22,0)
        GPIO.output(23,1)
    if (cnt==6):
        GPIO.output(17,0)
        GPIO.output(18,1)
        GPIO.output(22,1)
        GPIO.output(23,0)   
    if (cnt==7):
        GPIO.output(17,0)
        GPIO.output(18,1)
        GPIO.output(22,1)
        GPIO.output(23,1)	
    if (cnt==8):
        GPIO.output(17,1)
        GPIO.output(18,0)
        GPIO.output(22,0)
        GPIO.output(23,0)
    if (cnt==9):
        GPIO.output(17,1)
        GPIO.output(18,0)
        GPIO.output(22,0)
        GPIO.output(23,1)
    if (cnt>9):
        print("audi full")
        break