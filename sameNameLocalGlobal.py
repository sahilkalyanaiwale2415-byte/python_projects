def spam():
    global eggs # local variable
    eggs = "spam"
def dog():
    eggs = "don no 1" # local variable
def ham():
    print(eggs) # global variable

eggs = "goud" # global variable
ham()
