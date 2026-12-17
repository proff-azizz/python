## print the multiplication table of a number n 
number=int(input("Enter a number you want multiplication table of: "))
i=1
while i<=10:
    table=i*number
    print(number,"x",i,"=",table)
    i+=1

