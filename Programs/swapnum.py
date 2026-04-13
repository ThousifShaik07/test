a=int(input("Enter the number : "))
b=int(input("Enter the number : "))
print("Before swap",a,b)
a=a+b
b=a-b
a=a-b
print("After swap",a,b)

print("\n")

a=int(input("Enter the number : "))
b=int(input("Enter the number : "))
print("Before swap",a,b)
a,b=b,a
print("After swap",a,b)

print("\n")

a=int(input("Enter the number : "))
b=int(input("Enter the number : "))
print("Before swap",a,b)
a=a^b
b=a^b
a=a^b
print("After swap",a,b)


print("\n")

a=int(input("Enter the number : "))
b=int(input("Enter the number : "))
print("Before swap",a,b)
c=a
a=b
b=c
print("After swap",a,b)