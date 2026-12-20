# Wap to find the factorial of n.(n is the parameter)
user=int(input("Enter a number "))
def factorial(n):
    i=1
    for num in range(1,n+1):
        i*=num    
    return i

print(factorial(user))   

