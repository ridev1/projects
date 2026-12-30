def prime(num):
    if num < 2:
        return "Not prime"

    for i in range(2, num):
        if num % i == 0:
            return "Not prime"
    else:
        return "Prime"


num = int(input("Enter a number: "))
print(prime(num))