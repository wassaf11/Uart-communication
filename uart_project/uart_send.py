import serial
import time

ser = serial.Serial('/dev/ttyUSB0',115200,timeout =1)
time.sleep(0.5)
ser.write(b'hello stm32\n')
print("you sent : hellp stm32")

response = ser.readline().decode(errors='ignore').strip()

if response :
    print("Received:", response)
else :
    print('Np response from stm32')


ser.close()