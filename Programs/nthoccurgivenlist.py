def list1(words):
    n="greeks"
    for  i in range(len(words)):
        if words[i] == n:
            words.pop()
        return words
a=list1(['greeks', 'For', 'greeks'])
print(a)