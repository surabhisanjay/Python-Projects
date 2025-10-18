def locate_card(cards,query):
    #create a variable with position 0
    position = 0;
    #set up a loop for repitition
    while position < len(cards):
        if cards[position] == query:
            return position
        position+=1
    return -1

card_List=[1,1,2,3]
print(locate_card(card_List,5))







