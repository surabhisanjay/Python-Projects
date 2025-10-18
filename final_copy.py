import cv2
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from utils import *
import pytesseract
from PIL import Image
import tkinter
import os
from functools import partial
import pandas as pd
pytesseract.pytesseract.tesseract_cmd = '/usr/local/bin/tesseract'


# Funtions I've defined
def biggestContour(contours):
    biggest = np.array([])
    max_area = 0
    for i in contours:
        area = cv2.contourArea(i)
        if area > 50:
            peri = cv2.arcLength(i, True)
            approx = cv2.approxPolyDP(i, 0.02 * peri, True)
            if area > max_area and len(approx) == 4:
                biggest = approx
                max_area = area

    return biggest, max_area


def reorder(mypts):
    mypts = mypts.reshape((4, 2))
    mypts_New = np.zeros((4, 1, 2), dtype=np.int32)
    add = mypts.sum(1)
    mypts_New[0] = mypts[np.argmin(add)]
    mypts_New[3] = mypts[np.argmax(add)]
    diff = np.diff(mypts, axis=1)
    mypts_New[1] = mypts[np.argmin(diff)]
    mypts_New[2] = mypts[np.argmax(diff)]
    return mypts_New


def splitBoxes(img):
    rows = np.vsplit(img, 9)
    boxes = []
    for r in rows:
        cols = np.hsplit(r, 9)
        for box in cols:
            boxes.append(box)
    return boxes

def return_numbers(src):
    # Now we will read the image in our program
    # you have to put your image path in place of photo.jpg
    # Window name in which image is displayed
    window_name = 'Image'

    # Using cv2.cvtColor() method
    # Using cv2.COLOR_BGR2GRAY color space
    # conversion code
    img = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
    # cv2.imshow("image 0", img)
    img_blur = cv2.GaussianBlur(img, (5, 5), 1)  # adding Guassian Blur
    # cv2.imshow("image 0", img_blur)
    img_threshold = cv2.adaptiveThreshold(img_blur, 255, 1, 1, 11, 2)
    # cv2.imshow("image 1",img_threshold)


    # Displaying the image
    img_blank = np.zeros((450, 450, 0), np.uint8)

    # Find contour
    imgcontour = img.copy()
    imgBigcontour = img.copy()
    contours, hierarchy = cv2.findContours(img_threshold, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(imgcontour, contours, -1, (0, 255, 0), 3)  # draw all detected contours

    # Find the biggest contour and use it as sudoku
    biggest, maxArea = biggestContour(contours)

    if biggest.size != 0:
        biggest = reorder(biggest)
        cv2.drawContours(imgBigcontour, biggest, -1, (0, 0, 255), 25)
        pts1 = np.float32(biggest)  # prepare points for warp
        pts2 = np.float32([[0, 0], [450, 0], [0, 450], [450, 450]])
        matrix = cv2.getPerspectiveTransform(pts1, pts2)
        imgWarpColored = cv2.warpPerspective(img, matrix, (450, 450))
        imgDetectedDigits = img_blank.copy()

    numbers = []
    imgSolvedDigits = img_blank.copy()
    boxes = splitBoxes(imgWarpColored)
    for i in range(len(boxes)):
        img = cv2.imwrite("/Users/chandrikasanjay/PycharmProjects/pythonProject5/box{}.jpeg".format(i), boxes[i])
        img_box = cv2.imread("/Users/chandrikasanjay/PycharmProjects/pythonProject5/box{}.jpeg".format(i))
        kernel3 = np.array([[0, -1, 0],
                            [-1, 5, -1],
                            [0, -1, 0]])\

        sharpen = cv2.filter2D(src=img_box, ddepth=-1, kernel=kernel3)

        img_BGR = cv2.cvtColor(sharpen, cv2.COLOR_BGR2RGB)
        gray = cv2.cvtColor(img_BGR, cv2.COLOR_BGR2GRAY)
        sharpen_kernel = np.array([[-1, -1, -1], [-1, 9, -1], [-1, -1, -1]])
        sharpen = cv2.filter2D(gray, -1, sharpen_kernel)
        thresh = cv2.threshold(sharpen, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]
        thresh = cv2.normalize(thresh , None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX)
        res, thresh = cv2.threshold(thresh, 64, 255, cv2.THRESH_BINARY)

        # Fill everything that is the same colour (black) as top-left corner with white
        cv2.floodFill(thresh, None, (0, 0), 255)

        # Fill everything that is the same colour (white) as top-left corner with black
        cv2.floodFill(thresh, None, (0, 0), 0)

        # data = pytesseract.image_to_string(thresh, config='digits')
        data = pytesseract.image_to_string(thresh, lang='eng', \
                                           config='--psm 10 --oem 3 -c tessedit_char_whitelist=123456789')
        numbers.append(data)
        path="/Users/chandrikasanjay/PycharmProjects/pythonProject5/box{}.jpeg".format(i)
        os.remove(path)

    print(numbers)
    final_num = []
    for i in numbers:
        if i != "":
            final_num.append(int(i[0]))
        else:
            final_num.append(0)

    l=[8,17,26,35,44,53,62,71,80,89]
    #final_num[26]=4
    #final_num[78]=8
    for i in range(len(final_num)):
        if i in l and i!=0:
            print(final_num[i],end="\n")
        else:
            print(final_num[i],end=", ")

    """
    for i in range(len(l)):
        row =[]
        if i!=0:
            for j in range(l[i-1]+1,l[i]):
                row.append(final_num[j])
        else:
            for j in range(l[i]):
                row.append(final_num[j])
        final.append(row)"""
    return final_num

"""
#Window
loginwindow=tkinter.Tk()
loginwindow.geometry("400x150")
loginwindow.title("ENTER IMAGE")

#PATH LABEL AND PATH ENTRY BOX
pathLabel = tkinter.Label(loginwindow,text="Image File Path").grid(row=0,column=0)

src = tkinter.StringVar()
pathEntry = tkinter.Entry(loginwindow, textvariable = src).grid(row=0,column=1)

returnnumber = return_numbers(src )

#Login button
entrybutton=tkinter.Button(loginwindow,text="Enter",command=returnnumber).grid(row=4,column=0)
loginwindow.mainloop()

"""


src = cv2.imread("/Users/chandrikasanjay/PycharmProjects/pythonProject5/grid7.png")
path="/Users/chandrikasanjay/PycharmProjects/pythonProject5/grid8.jpeg"
return_numbers(src)

