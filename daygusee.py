import random , sys
def get_answer(answer_number):
    if answer_number == 1:
        return "bad day"
    elif answer_number==2:
        return "good day"
    elif answer_number==3:
        return "uncertain"
    elif answer_number==4:
        return "very bad"
    elif answer_number==5:
        return "very good day"
    elif answer_number==6:
        return "very uncertain day"
    elif answer_number==7:
        return "good but bad day"
    elif answer_number==8:
        return "good but uncertyain day"
    elif answer_number==9:
        return "good breakup day"
a = ()
print("ask yes or no question")
a = input(">>>")
if a == "NO" or a == "no":         #print(get_answer(random.randint(1, 9)))
    SystemExit()
elif a== "YES" or a == "yes" :

    

 
    
    r = random.randint(1,9)
    get_answer(r)
    fortune = get_answer(r)
    print(fortune)