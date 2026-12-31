def second_largest(num):
    sort_data=sorted(num)
    return f"2nd largest: {sort_data[-2]}"

num=input("enter the numbers: ")
num=list(map(int, num.split()))

print(second_largest(num))