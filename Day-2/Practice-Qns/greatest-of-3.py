input1=int(input("Enter the first number:"))
input2=int(input("Enter the second number:"))
input3=int(input("Enter the third number:"))
if(input1>input2 and input2>input3):
    greatest=input1
elif(input2>input1 and input1>input3):
    greatest=input2
else:
    greatest=input3        
print("The greatest of them all is : ",greatest)    