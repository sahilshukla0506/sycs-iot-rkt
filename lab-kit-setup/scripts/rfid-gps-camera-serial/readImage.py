import cv2
img=cv2.imread('/home/pi/Desktop/SYBSC@2020/test_photo.jpg')
cv2.imshow('MY image',img)
cv2.waitKey(0)
cv2.destroyAllWindows()