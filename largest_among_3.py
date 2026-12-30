def large(a,b,c):
    if a>b and a>c:
        return f"{a} is greatest"
    elif b>a and b>c:
        return f"{b} is greatest"
    else:
        return f"{c} is greatest"
a=int(input("enter the 1st number: "))
b=int(input("enter the 2nd number: "))
c=int(input("enter the 3rd number: "))

print(large(a,b,c))
