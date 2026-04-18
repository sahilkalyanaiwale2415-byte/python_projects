import random , sys
print ("Rock,Paper,Scissors")

win = 0
loss = 0
tie = 0

while True:
    print(win, "win", loss,"loss", tie , "tie")
    while True :
        print("chosse your move : (r)ock (p)aper (s)cissor or (q)uit")
        player_move = input("your move = ")
        if player_move == "q" :
            sys.exit()
        if player_move == "r" or player_move == "p" or player_move == "s":
            break
        print("one of the movr r,p,s or q")
    # display what is player move
    if player_move == "r":
        print("rock versues...")
    elif player_move == "s":
        print("scissors versues...")
    elif player_move== "p":
        print("paper versues...")

    #display computer mover
    move_number = random.randint(1,3)
    computer_move = "" #computer move should be string
    if move_number == 1 :
        computer_move ="p"
        print("computer move = rock ")
    elif move_number == 2 :
        computer_move = "r"
        print("computer move = paper")
    elif move_number == 3:
        computer_move = "s"
        print("computer move = scissor")

    #recording win tie looss
    if computer_move == player_move :
        print("it is a tie")
        tie = tie + 1
    elif computer_move == "r" and player_move == "p" :
        print("you won")
        win = win + 1
    elif computer_move == "r" and player_move == "s" :
        print("you loss")
        loss = loss + 1
    elif computer_move == "p" and player_move == "r" :
        print("you loss")
        loss = loss + 1
    elif computer_move == "p" and player_move == "s" :
        print("you won")
        win = win + 1
     
    elif computer_move == "s" and player_move == "p" :
        print("you loss")
        loss = loss + 1
    elif computer_move == "s" and player_move == "r" :
        print("you win")
        win = win + 1

        