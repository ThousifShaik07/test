a=6
for i in range(a):
    for s in range(a-i):
        print(" ",end=" ")
    for j in range(2*i-1):
        print("*",end=" ")
    print()