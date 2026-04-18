spam = ['apples', 'bananas', 'tofu', 'cats']
empty = []
def function(parametr) :
    if not parametr:
        return "list is empty"
    if len(parametr) == 1:
        return str(parametr)
    
    
    return " ,".join(parametr[:-1]) + ", and" + parametr[-1] #new to learn 

function(spam)
print(function(empty))
print(function(spam))

