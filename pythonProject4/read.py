import cv2 as cv

img = cv.imread("opencv/dog_image.jpeg" )
cv.imshow("dog", img)
cv.waitKey(1000)

capture = cv.VideoCapture(0)
capture.set(3,480)
capture.set(4,640)