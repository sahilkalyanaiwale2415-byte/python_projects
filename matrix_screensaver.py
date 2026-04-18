import random,sys,time

width = 70 #no of columns

try :
    # For each column, when the counter is 0, no stream is shown.
    # Otherwise, it acts as a counter for how many times a 1 or 0
    # should be displayed in that column.

    columns = [0] * width
    while True : #loop over each column     infinite loop
        for i in range(width):
            if random.random() < 0.02 :
                # If you want the streams to be denser or sparser, you can increase or decrease this number, respectively
                columns[i] = random.randint(4,14)

            if columns[i] == 0:
                print("  ",end = "")
            else:
                print(random.choice([0,1]),end = "")
                columns[i] -= 1
    print() # print new line
    time.sleep(0.1)
except KeyboardInterrupt:
    sys.exit()

