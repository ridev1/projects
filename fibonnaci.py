def fibonaaci(num):
    a=0 
    b=1 
    series=[]
    for i in range(num):
        series.append(a) 
        c=a+b
        a=b 
        b=c 
    return f"the fibonacci series: {series}"

num=int(input("enter the numbers: "))
print(fibonaaci(num))