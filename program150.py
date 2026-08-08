a = 19

while a != 1:
    b = str(a)
    c = []

    for i in b:
        c.append(int(i) * int(i))

    a = sum(c)

print(True)