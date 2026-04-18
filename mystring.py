while True :
   print("what is you age ")
   age = input(">>")
   if age.isdecimal() :
      break
   print("write your proper age")

while True: 
   print("what is password")
   password = input(">>")
   if password.isalnum() : #tells if special character is added
      break
   print("passwords contain numbers and alphabet")