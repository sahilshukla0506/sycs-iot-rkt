from gpiozero import MCP3008

import time

pot0= MCP3008(channel=0)
 

while True:
    
    print(pot0.value*1023)
    
    time.sleep(1)