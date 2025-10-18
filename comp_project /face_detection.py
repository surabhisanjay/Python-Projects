import cv2 as cv



"""
#img = cv2.imread("../../Documents/GWC/gwcSS/Screenshot 2022-10-28 at 5.22.45 PM.png", "img")
word = "NEHARIKA"
print(word[-8:-4])
print(word[::2])"""

word = "Hello World"
hello = word[:5]
world = word[6:]

final_word = "#".join([hello,world])
word2 = hello+"#"+world 
print(word2)
print(word[7])





n1 = int(input("enter a no "))
if n1%2==0: 
    print("no is even")
else:
    print("odd")
n2=int(input("enter a second no"))
if n2%n1==0:
    print("n1 is a divisor")



    