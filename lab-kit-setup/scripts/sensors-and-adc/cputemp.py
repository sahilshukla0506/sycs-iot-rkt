import time
import random
import os
print('system ready')
while True:
    #temperature=random.randint(1,100) # simulation tem
    dev = os.popen('/opt/vc/bin/vcgencmd measure_temp')
    cpu_temp = dev.read()[5:-3]
    temperature=(cpu_temp)
    print("CPU TEMP :",cpu_temp)
    time.sleep(10)


