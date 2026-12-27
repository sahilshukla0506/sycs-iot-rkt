import time, os, urllib , requests

MAX_TEMP = 37
MIN_T_BETWEEN_WARNINGS = 60 # Minutes

BASE_URL = 'https://api.thingspeak.com/apps/thingtweet/1/statuses/update/'
KEY = '59UXVGFOSU1NA52S'#TIMWBNREOYZEAYIW
#'59UXVGFOSU1NA52S'

def send_notification(temp):
    status = 'Hello Raspberry Pi getting hot. CPU temp=' + temp
    data =( {'api_key' : KEY, 'status': status})
    response = requests.post(url=BASE_URL, data=data)
    print(response)
    '''
    if temperature >70:
       url='https://api.thingspeak.com/apps/thingtweet/1/statuses/update'
       data1={'api_key':'59UXVGFOSU1NA52S','status':'how r u'}
       x=requests.post(url,data=data1)
       print(x.text)
      '''      
    
def cpu_temp():
    dev = os.popen('/opt/vc/bin/vcgencmd measure_temp')
    cpu_temp = dev.read()[5:-3]
    return cpu_temp
    
while True:
    temp = cpu_temp()
    print(type(temp));
    print(type(MAX_TEMP));
    print("CPU Temp (C): " + str(temp))
    if (temp) > "37":
        print("CPU TOO HOT!")
        send_notification(temp)
        print("No more notifications for: " + str(MIN_T_BETWEEN_WARNINGS) + 
" mins")
        time.sleep(MIN_T_BETWEEN_WARNINGS * 60)
    time.sleep(1)