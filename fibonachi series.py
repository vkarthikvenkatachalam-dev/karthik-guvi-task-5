def fibonacci(n):
    if n <=1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

list1 = [1,2,3,4,5,6,7,8,9]
fib = lambda n: fibonacci(n)
for i in list1:
    print(f"fibonacci({i}) = {fib(i)}")


