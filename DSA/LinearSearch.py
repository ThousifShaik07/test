def search(list,n):
    i = 0
    while i<len(list):
        if list[i] == n:
            return i
        i = i + 1
    return -1
        


arr = [5,8,4,6,9,2]
n = 9
result = search(arr,n)
if result != -1:
    print(f"Found at {result}")
else:
    print("Not Found")