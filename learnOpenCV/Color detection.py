
import cv2
import numpy as np
path = "Resources/baby1.jpeg"

def empty():
    pass



cv2.namedWindow("Track Bars")
cv2.resizeWindow("Track Bars", 640, 240)
cv2.createTrackbar("HUE MIN", "Track Bars", 0, 179, empty)
cv2.createTrackbar("HUE MAX", "Track Bars", 179, 179, empty)
cv2.createTrackbar("SAT MIN", "Track Bars", 0, 255, empty)
cv2.createTrackbar("SAT MAX", "Track Bars", 255, 255, empty)
cv2.createTrackbar("VAL MIN", "Track Bars", 0, 255, empty)
cv2.createTrackbar("VAL MAX", "Track Bars", 255, 255, empty)
while True :
    img = cv2.imread(path)
    imgHSV = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h_max = cv2.getTrackbarPos("HUE MAX", "Track Bars")
    h_min = cv2.getTrackbarPos("HUE MIN", "Track Bars")
    sat_max = cv2.getTrackbarPos("SAT MAX", "Track Bars")
    sat_min = cv2.getTrackbarPos("SAT MIN", "Track Bars")
    val_max = cv2.getTrackbarPos("VAL MAX", "Track Bars")
    val_min = cv2.getTrackbarPos("VAL MIN", "Track Bars")
    lower = np.array([h_min, sat_min, val_min])
    upper = np.array([h_max, sat_max, val_max])
    mask1 = cv2.inRange(imgHSV, lower, upper)
    imgResult = cv2.bitwise_and(img, img,mask = mask1)
    cv2.imshow("Original", img)
    cv2.imshow("HSV", imgHSV)
    cv2.imshow("mask", mask1)
    cv2.imshow("imgResult", imgResult)
    print(h_min,h_max,val_min,val_max,sat_min,sat_max)


    cv2.waitKey(1000)