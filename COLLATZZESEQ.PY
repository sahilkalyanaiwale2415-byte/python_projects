num = int(input("enter the digit = "))
def collatze(num):
    print(num)
    if num == 1:
        return (1)
    elif num % 2 == 0:
        #print(num//2)
        return collatze(num//2)
    else:
        #print(3*num+1)
        return collatze(3*num+1)

collatze(num)
