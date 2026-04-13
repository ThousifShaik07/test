def sumofarr(n):
    return sum(n)
a=sumofarr([1,2,3,4,5])
print(a,"\n")

# without using sum function

def sumofarray(n):
    count=0
    for i in n:
        count+=i
    return count
b=sumofarray([1,2,3,4,5])
print("The sum of array is :",b)


