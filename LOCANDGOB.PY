def spam():
    global eggs #Because eggs is declared global at the top of spam() ❶, setting eggs to 'spam'❷ changes the value of the globally scoped eggs. No local eggs variable is ever created.
     
    eggs = "anda"
eggs = "fuck you"
spam()
print(eggs)