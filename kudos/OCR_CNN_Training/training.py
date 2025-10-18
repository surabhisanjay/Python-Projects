# 👇️ use correct version of Python when creating VEN
import numpy as np
import cv2
import os
import cv2
#####################
"""path ='myData'
#################
myList = os.listdir(path)
print(myList)

print(len(myList)) 
noOfClasses= len(myList)
for x in range(0,noOfClasses):
    mypics =os.listdir(path+'/'+str(x))"""
from tkinter import *
from PIL import Image,ImageTk
#Create an instance of Tkinter frame or window
win= Tk()
#Set the geometry of tkinter frame
# Import required libraries
from tkinter import *
from PIL import ImageTk, Image

# Create an instance of tkinter window
win = Tk()

# Define the geometry of the window
win.geometry("700x500")

frame = Frame(win, width=600, height=400)
frame.pack()
frame.place(anchor='center', relx=0.5, rely=0.5)

# Create an object of tkinter ImageTk
img = ImageTk.PhotoImage(Image.open("/Users/chandrikasanjay/PycharmProjects/kudos/grid0.png"))

# Create a Label Widget to display the text or Image
label = Label(frame, image = img)
label.pack()

win.mainloop()

