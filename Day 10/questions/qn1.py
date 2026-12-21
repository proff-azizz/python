## program to check even or odd 
inp=int(input("Enter a number you want to check: "))
def check(n):
    if(n%2==0):
        print("Even")
    if(n%2!=0):
        print("ODD")
check(inp)
