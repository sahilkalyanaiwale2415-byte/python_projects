import random
for i in range(100) :
    if random.randint(0,1) == 0 :
        print("H ,",end = "")
    if random.randint(0,1) == 1 :
        print("T ,",end = "")
print()
    