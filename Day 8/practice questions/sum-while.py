## wap a program to find the sum of first n natural numbers.
input=int(input("Enter a natural number"))
sum=0
for nat in range(1,input+1,1):
    
    sum+=nat
print("sum of natural number is",sum)