def number_di(divide_by):
    return(42/divide_by)
try:
#try claause
    print(number_di(1))
    print(number_di(14))
    print(number_di(15))
    print(number_di(0))
    print(number_di(188))
    print(number_di(178))
except ZeroDivisionError:
    print("error: invalid argument")
