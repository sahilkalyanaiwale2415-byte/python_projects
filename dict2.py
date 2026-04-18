# checking whetheer the key exist

foods = {
    "samosa" : 2,
    "vadapav" : 5,
    "bhel" : 14,
}

print("i am bringing",str(foods.get('samosa', 0)),"samosa")
print("i am bringing",foods.get('milk',0),"milk")