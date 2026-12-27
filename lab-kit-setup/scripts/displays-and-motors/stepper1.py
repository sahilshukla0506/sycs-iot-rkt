#!/usr/bin/env python
 
# import required libs
import time
import RPi.GPIO as GPIO

GPIO.cleanup() #cleaning up in case GPIOS have been preactivated
 
# Use BCM GPIO references
# instead of physical pin numbers
GPIO.setmode(GPIO.BCM)
 
# be sure you are setting pins accordingly
# GPIO17,GPIO18,GPIO22,GPI23
StepPins = [17,18,22,23]
 
# Set all pins as output
for pin in StepPins:
    GPIO.setup(pin,GPIO.OUT)
    GPIO.output(pin, False)

#wait some time to start
time.sleep(0.5)
 
# Define some settings
StepCounter = 0
WaitTime = 0.0015
 
# Define simple sequence
StepCount1 = 4
 
#print(Seq1)
Seq1 = [1,0,0,0]
Seq2 = [0,1,0,0]
Seq3 = [0,0,1,0]
Seq4 = [0,0,0,1]
 
# Define advanced sequence
# as shown in manufacturers datasheet
 
# Start main loop
try:
    
    while True:
                  
        for j in range(4):
                                            
            GPIO.output(StepPins[j],Seq1[j])
            print(StepPins[j],Seq1[j])
            time.sleep(0.1)
        #x=input("Enter key")  
        for j in range(4):
                                            
            GPIO.output(StepPins[j],Seq2[j])
            print(StepPins[j],Seq2[j])
            time.sleep(0.1)
        #x=input("Enter key")   
        for j in range(4):
                                            
            GPIO.output(StepPins[j],Seq3[j])
            print(StepPins[j],Seq3[j])
            time.sleep(0.1) 
        #x=input("Enter key")
        for j in range(4):
                                            
            GPIO.output(StepPins[j],Seq4[j])
            print(StepPins[j],Seq4[j])
            time.sleep(0.1) 
        #x=input("Enter key")
  # If we reach the end of the sequence
  # start again
    
    
 
  # Wait before moving on
     
except:
  GPIO.cleanup();
 


