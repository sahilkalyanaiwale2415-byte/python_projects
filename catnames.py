cat_names = []
while True :
    print("enter the name of cat", str(len(cat_names)),"or press nothingt to stop")
    name = input()
    if name == " ":
        break
    cat_names = cat_names + [name]
print("the names of cat6s are")
for name in cat_names:
    print(" ",name)
