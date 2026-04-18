BIRTHDAY = {
    "SAHIL" : "24 MAY",
    "CRUSH" : "1 MAY",
    "CRUSH TEACHER" : "4 APRIL"
}

while True:
    print("write your name : (blank to quite)")
    name = input()
    if name == "" :
        break
    if name in BIRTHDAY :
        print("wishing you happy birthday on ", BIRTHDAY[name], name)
    else:
        print("unable to find name in database",name)
        print("what is your birthday")
        bday = input()
        BIRTHDAY[name] = bday
        print("databae updated")