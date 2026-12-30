def fact(n):
    factor=1
    if n<0:
        return f"please, enter positive number"
    elif n==0:
        return f"factorial: 1"
    else:
        for n in range(1,n+1):
            factor=factor*n
        return f"factorial: {factor}"

n=int(input("enter a number: "))
print(fact(n))
