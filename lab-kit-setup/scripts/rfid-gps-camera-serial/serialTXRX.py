import serial
import time
ser=serial.Serial(
    port='/dev/ttyUSB0',
    baudrate=9600,
    parity=serial.PARITY_NONE,
    stopbits=serial.STOPBITS_ONE,
    bytesize=serial.EIGHTBITS,
    timeout=1)
counter=10
while 1:
    ser.write(str(counter).encode()) #transmit  data serial
    #ser.write('HI BMW'.encode())
    p=ser.readline()
    print(p)
    counter=counter+1
    time.sleep(1)