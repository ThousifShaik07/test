def fab(n):
    a,b=0,1
    print("The fibonacci series",a,b,end=" ")
    for i in range(2,n+1):
        c=a+b
        a=b
        b=c
        print(c,end=" ")
fab(10)
