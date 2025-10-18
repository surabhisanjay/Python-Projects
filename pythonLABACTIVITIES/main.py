def Modify():
    names = ["writing","badminton","football", "reading", "hockey" , "dancing", "basketball"]
    n = 2
    for i in range(n):
        hb = input("enter a hobby: ")
        if hb not in names:
            names.append(hb)
        else:
            continue# adding more hobbies

    sports = ["hockey", "badminton", "basketball", "football"]  # list of sports
    newList = []
    for i in names:
        if i not in sports:
            newList.append(i)
    for i in names:
        if i in sports:
            newList.append(i)
    print(newList)


Modify()
