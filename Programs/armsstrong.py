def armsstrong(n):
    str_len=str(n)
    power=len(str_len)
    count=0

    for i in str_len:
        count+=int(i)**power

    if count==n:
        print("Arms")
    else:
        print("NotArms")

armsstrong(153)