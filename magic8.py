#The multiple assignment trick (technically called tuple unpacking) is a shortcut that lets you assign multiple variables with the values in a list in one line of code. 

import random,sys

messages = ['It is certain',
    'It is decidedly so',
    'Yes definitely',
    'Reply hazy try again',
    'Ask again later',
    'Concentrate and ask again',
    'My reply is no',
    'Outlook not so good',
    'Very doubtful']

print("Ask Your question YES or NO")

answer = input(">>>")
if answer == "no" or answer == "NO":
    sys.exit()
if answer == "YES" or answer == "yes":
    print(messages[random.randint(0,len(messages)-1)])#The random.randint(0, len(messages) - 1) call produces a random number to use for the index, regardless of the size of messages. 
else:
    print("please give appropriate response")
