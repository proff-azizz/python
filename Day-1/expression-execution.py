#Expression Execution 
#1 - String and numeric value can be operated using * 
a,b=2,3
txt=" python "   
print(a*txt*b)

#2 - String and String can operate using + (concatenation)

a,b="2",3
txt = "@ "
print((a+txt)*b)


#3 - Numeric values Can operate with all arithmetic operators

a,b=10,5
c,d,e,f,g,h,i=a+b,a-b,a*b,a/b,a//b,a%b,a**b
print(c,d,e,f,g,h,i)
print(type(f))
