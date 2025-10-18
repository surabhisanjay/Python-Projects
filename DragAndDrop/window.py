import cv2
from tkinter import *
from tkinter import ttk, filedialog
from tkinter.filedialog import askopenfile
import os

# Create an instance of tkinter frame
win = Tk()

# Set the geometry of tkinter frame
win.geometry("700x350")
w = []
def open_file():
   global w
   file = filedialog.askopenfile(mode='r', filetypes=[('Image Files', '*.png')])
   if file:
      filepath = os.path.abspath(file.name)
      w.append(filepath)
      print(w[0])
      img = cv2.imread(filepath)

      Label(win, text="The File is located at : " + str(filepath), font=('Aerial 40')).pack()



# Add a Label widget
label = Label(win, text="Please insert your sudoku image", font=('Georgia 50'))
label.pack(pady=10)
# Create a Button
ttk.Button(win, text="Browse", command=open_file).pack(pady=20)
win.mainloop()


print(w)