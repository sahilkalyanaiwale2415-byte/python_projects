#english to piglatin

print("enter the text which you want to convert in pig latin")
message = input("enter the text == ")

vowels = ('a','e','i','o','u')
pig_latin = []
for word in message.split() :
    #separate non words at the beginning of progrm

    prefix_non_letter =  ""
    while len(word) > 0 and not word[0].isalpha():
        prefix_non_letters += word[0]
        word = word[1:]
    if len(word) == 0:
        pig_latin.append(prefix_non_letters)
        continue