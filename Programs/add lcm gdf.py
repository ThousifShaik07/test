def gcd(a,b):
    while b!=0:
        a,b=b,a%b
    return a
def lcm(a,b):
    return (a*b) // gcd(a,b)

a=12
b=18
print("The GCD : ",gcd(12,18))
print("The LCM : ",lcm(12,18))
    