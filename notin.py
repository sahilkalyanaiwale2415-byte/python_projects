cat_names = ["Prathamesh","abrar","akash","ashish"]
print("enter the pet name")
name = input()
if name not in cat_names:
    print("name not in list",name)
else:
    print("name found", name)


