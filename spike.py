#Let’s create another scrolling animation program. This program uses string replication and nested loops to draw spikes
import sys,time
try:
    while True: # increasing dashing line
        for i in range(1,9):
            print("-"*(i*i))
            time.sleep(0.5)
        for i in range(9,1,-1): #decreasing dashing line
            print("-"*(i*i))
            time.sleep(0.5)
except KeyboardInterrupt:
    sys.exit()

