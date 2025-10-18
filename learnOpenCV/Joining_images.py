import cv2
import numpy as np
img = cv2.imread("Resources/baby1.jpeg")
print(img.shape)
imgResize = cv2.resize(img, (200, 300))
print(imgResize.shape)
#cv2.imshow("Image", img)
#cv2.imshow("Image Resized", imgResize)

imgCropped = img[0:200, 300:500]
cv2.imshow("CROPPED", imgCropped)

cv2.waitKey(0)