import picamera
from time import sleep

# Create object for PiCamera class
camera = picamera.PiCamera()

try:
    # Set resolution and brightness
    camera.resolution = (1024, 768)
    camera.brightness = 60
    camera.start_preview()
    sleep(5)

    # Capture and save image
    camera.capture("/home/pi/Desktop/pic1.jpg")
    camera.stop_preview()
    print("Image saved to /home/pi/Desktop/pic1.jpg")
finally:
    camera.close()
