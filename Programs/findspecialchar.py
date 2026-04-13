import re
str= "Welcome@#$%^Python****@!~"
regex=re.compile('[!@#$%^&*()_+*-/~]')
if regex.search(str) == None:
    print("There are no special character present in the string")
else:
    print("String contain sepcial charachter")