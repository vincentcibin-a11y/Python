a=input("Enter sentance")
vowels=0
consonants=0
for i in a:
    if i in 'aeiou':
        vowels=vowels+1
    elif i==" ":
        print("space")
    else:
        consonants=consonants+1
print(vowels)
print(consonants)

