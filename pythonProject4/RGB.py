import cv2 as cv
import numpy as np
kernel = np.ones((5,5),np.uint8)
img = cv.imread('opencv/dog_image.jpeg')
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

#cv.imshow("gray scale image",gray)

#edge detector
edge = cv.imread("opencv/sudoku.png")
imgCanny = cv.Canny(edge,100,100)
cv.imshow("edges ",imgCanny)
imgDil= cv.dilate(imgCanny,kernel)

cv.imshow("dilated image", imgCanny)
cv.waitKey(0)
