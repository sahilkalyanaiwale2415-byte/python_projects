msg = "kjdffdhdehsaxuisasdcsdcc,sdkcfjsdhcsd7cedfdc63c+" \
"65cdscjhcgccxcchxchcxccdickxnmxci h"
count = {}

for character in msg :
    count.setdefault(character,0)
    count[character] = count[character]+1
print(count)
    