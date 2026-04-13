a=[1,2,3,4,5,10,12,10,23,52,62,10]
count=0
for i in range(len(a)):
    if a[i]==10:
        count+=1
print(count)