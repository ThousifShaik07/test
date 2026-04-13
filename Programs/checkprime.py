def prime(n):
    if n<=1:
        return "Not a prime"
    elif n>1:
        for i in range(2,int(n**0.5)+1):
            if n%i==0:
                return "Not a prime"
        else:
            return "Prime"
    return "Prime"

x=int(input("Enter the number : "))
print(prime(x))