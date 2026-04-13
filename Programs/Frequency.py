arr = [1,2,2,2,1,3,6,6,4,5,4,5,1,5]
frequency={}
for ele in arr:
    if ele in frequency:
        frequency[ele]+=1
    else:
        frequency[ele]=1
print(frequency)