pos=-1
def search(list,n):
            for i in range(len(list)):
                  if list[i] == n:
                    globals() ["pos"]=i
                    return True
            return False
    
arr = [4,5,6,8,7,9,3]
n = 5
if search(arr,n):
    print("Found at",pos)
else:
    print("NotFound")




