a=4
for i in range(a):
    for s in range(a-i-1):
        print(end=" ")
    for j in range(i+1):
        print("*",end=" ")
    print()