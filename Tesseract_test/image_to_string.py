# importing the libraries
import cv2
import pytesseract
import numpy as np
# setting the path of pytesseract exe
# you have to write the location of
# on which your tesseract was installed
pytesseract.pytesseract.tesseract_cmd = '/usr/local/bin/tesseract'

# Now we will read the image in our program
# you have to put your image path in place of photo.jpg
img = cv2.imread("/Users/chandrikasanjay/Documents/kudos_images/newbox3.jpeg")

# Our image will read as BGR format,
# So we will convert in RGB format because
# tesseract can only read in RGB format
image = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
sharpen_kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
sharpen = cv2.filter2D(gray, -1, sharpen_kernel)
thresh = cv2.threshold(sharpen, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]


# For getting the text and number from image
print(pytesseract.image_to_string(img))
data = pytesseract.image_to_string(thresh, lang='eng', config='--psm 6')
print(type(data))
num = int(data)
print(num)
# For displaying the original image
cv2.imshow("result", img)
cv2.waitKey(0)
