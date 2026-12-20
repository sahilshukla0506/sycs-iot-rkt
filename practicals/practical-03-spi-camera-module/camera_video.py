import picamera

camera = picamera.PiCamera()

try:
    camera.resolution = (640, 480)
    print("Recording started...")

    # Start recording in H.264 format
    camera.start_recording("/home/pi/Desktop/rec.h264")
    camera.wait_recording(10)

    # Stop recording
    camera.stop_recording()
    print("Video recording stopped and saved to /home/pi/Desktop/rec.h264")
finally:
    camera.close()
