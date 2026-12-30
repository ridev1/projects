def ev(num):
    num=abs(num)
    if num%2==0:
        return f"{num} is even"
    else:
        return f"{num} is odd"
num=int(input("enter the number: "))
print(ev(num))