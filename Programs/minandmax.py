a=[1,2,3,6,5]
print(max(a))
max=a[0]
n=len(a)
for i in range(n):
    if a[i]>max:
        max=a[i]
print("The max of array : ",max)


print()

b=[3,5,6,9,8,0]
print(min(b))
min=b[0]
n=len(b)
for  i in range(n):
    if b[i]<min:
        min=b[i]
print("The min of array : ",min)


