coin = []
import random
numbeer_of_straek = 0
for i in range (10000):
    coin = []
    for i in range(100):
    
        if random.randint(0,1) == 0:
            coin.append("H")
        else:
            coin.append("T")


    streak = 1

    for i in range(1,len(coin)):
        if coin[i] == coin[i-1]:
            streak += 1
        else:
            streak = 1
        if streak == 6:
            numbeer_of_straek += 1
            break
print(numbeer_of_straek)
        #A counter that starts at 1 (because the first coin you look at is already a "streak" of one).
# i: The current coin we are looking at.
# i-1: The coin that came right before it.
print(f"Total streaks found: {numbeer_of_straek}")
print(f"Chance of streak: {numbeer_of_straek / 100}%")




