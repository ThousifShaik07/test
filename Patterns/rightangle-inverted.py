a=4
for i in range(a,0,-1):
    for s in range(a-i):
        print(" ",end=" ")
    for j in range(i):
        print("*",end=" ")
    print()