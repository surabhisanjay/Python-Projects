import cv2
import numpy as np

# create a matrix of zeroes
img = np.zeros((512, 512, 3), np.uint8)
print(img)
#img[200:300,100:300] = 255, 0, 0
cv2.line(img, (0, 0), (img.shape[0], img.shape[1]), (180, 255, 50), 10)
cv2.rectangle(img, (0, 0), (250, 350), (255, 255, 255), cv2.FILLED)
cv2.putText(img, "I love aloo ", (300, 50), cv2.FONT_ITALIC, 5, (10, 200, 150), 1)
cv2.imshow("fat", img)
cv2.waitKey(0)
