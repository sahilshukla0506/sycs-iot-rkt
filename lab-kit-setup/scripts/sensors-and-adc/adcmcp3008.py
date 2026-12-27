from gpiozero import MCP3008

import time

pot0= MCP3008(channel=0)
time.sleep(0.1)
pot1= MCP3008(channel=1)
time.sleep(0.1)
pot2= MCP3008(channel=2)
time.sleep(0.1)
pot3= MCP3008(channel=3)
time.sleep(0.1)
pot4= MCP3008(channel=4)
time.sleep(0.1)
pot5= MCP3008(channel=5)
time.sleep(0.1)
pot6= MCP3008(channel=6)
time.sleep(0.1)
pot7= MCP3008(channel=7)
time.sleep(0.1)

while True:    
    print(pot0.value*1023)
    print(pot1.value*1023)
    print(pot2.value*1023)
    print(pot3.value*1023)
    print(pot4.value*1023)
    print(pot5.value*1023)
    print(pot6.value*1023)
    print(pot7.value*1023)
    print("All channels over")
    
    
    #time.sleep(1)