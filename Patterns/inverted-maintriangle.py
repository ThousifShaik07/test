a=4
for i in range(a):
    for s in range(i):
        print(end= " ")
    for j in range(a-i):
        print("*",end=" ")
    print()