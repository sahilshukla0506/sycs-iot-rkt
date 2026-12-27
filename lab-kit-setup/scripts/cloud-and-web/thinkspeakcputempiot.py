import time
#import urllib3
import urllib.request as urllib
import random
import os
key='TIMWBNREOYZEAYIW'# give key
#https://api.thingspeak.com/update?api_key=JVJP36L9P0VCNC86&field1=0
print('system ready')
url='https://api.thingspeak.com/update?api_key=TIMWBNREOYZEAYIW'
print('wait')
while True:
    #temperature=random.randint(1,100) # simulation tem
    dev = os.popen('/opt/vc/bin/vcgencmd measure_temp')
    cpu_temp = dev.read()[5:-3]
    temperature=(cpu_temp)
    humidity=random.randint(1,100)
    '''
    if temperature >70:
       url='https://api.thingspeak.com/apps/thingtweet/1/statuses/update'
       data1={'api_key':'59UXVGFOSU1NA52S','status':'how r u'}
       x=requests.post(url,data=data1)
       print(x.text)
      '''    
    finalURL=url+"&field1=%s&field2=%s"%(temperature,humidity)
    print(finalURL)
    s=urllib.urlopen(finalURL)
    print(s)
    s.close()
    time.sleep(10)

