import cv2
# a function to read the
def read_img():
    # I wanted the user to have the liberty to choose the image
    print("Enter image name: ")
    image_url = input()
    #image url also conatins the image extension eg. .jpg or .png
    #reading in greayscale
    img = cv2.imread(image_url, img = cv2.imread(image_url, cv2.IMREAD_GRAYSCALE))
