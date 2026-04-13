from functools import *
a=[1,2,3,4,5]
b=(reduce(lambda a,b:a+b,a))
print(b)
print(sum(a))



