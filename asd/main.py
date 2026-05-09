def recursion(x,n):
    if n > 0:
        return x * recursion(x,n-1)
    else:
        return 1 


result = recursion(2,3)
print(result)

