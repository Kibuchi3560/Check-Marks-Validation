## fibonacci sequence

def fibonacci(num):
    list = []
    fib = []
    for i in range(num):
        list.append(str(i))
    count = 0
    
    while count < len(list):
        fib.append(list[count]+ list[count + 1])
        count +=1
    return fib

print(fibonacci(7))




