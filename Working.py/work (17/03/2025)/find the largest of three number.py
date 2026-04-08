def large(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
result=large(80,60,90)
print("The largest number: ", result)