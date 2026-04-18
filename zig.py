import sys,time 
indent = 0 #how many spavce to indent
indent_increasing = True #to change the direction

try :
    while True :
        print(' '*indent,end = "")
        print("********")
        time.sleep(0.1)

        if indent_increasing :
            #increasing the no of spacesd
            indent = indent + 1
            if indent == 20 :
                indent_increasing = False#change the direction
        else:
                #decreasing the number of indent
            indent = indent - 1
            if indent == 0:
                indent_increasing = True

except KeyboardInterrupt:
    sys.exit()
        

