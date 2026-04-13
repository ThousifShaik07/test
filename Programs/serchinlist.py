def findlist(ele,mylist=[1,6,3,5,3,4]):
    if ele in mylist:
        return "Element Found"
    return "Element NotFound"
a=findlist(100)
print(a)
