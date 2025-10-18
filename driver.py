from number_recognition import NumberRecognizer

n = NumberRecognizer()

n.init() # create a model
n.load() # load the model

num = n.recognize('/Users/chandrikasanjay/PycharmProjects/pythonProject5/no4.jpeg') # recognise the image
print(f"the number is {num}")