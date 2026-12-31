def numb_analyz(num):
    largest=max(num)
    print(f"largest: {largest}")

    smallest=min(num)
    print(f"smallest: {smallest}")

    total=sum(num)
    print(f"total: {total}")

    average=total/len(num)
    print(f"average: {average}")

    numbers=[]
    for number in num:
        if number%2==0:
            numbers.append(f"{number}: even")
        else:
            numbers.append(f"{number}: odd")
    print(numbers)
num=input("enter the numbers: ")
num=list(map(int, num.split()))

if not num:
    print("please enter the number: ")
else:
    numb_analyz(num)