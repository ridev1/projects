def luist(number):
    total=sum(number)
    average=total/len(number)

    return f"({total}, {average})"

number=input("enter the number: ")
number=list(map(int, number.split()))
print("list:",number)
print(luist(number))