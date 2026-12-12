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

#4 - Arithmetic expression with integer and float will result in float 
a,b=5,3.0
print(a+b)


#5 - Result of division operator of two integer will be float 
a,b=15,5
c=a/b
print(c)
print(type(c))

#6 - Integer Division with float and integer will give integer displayed as float (this gives a round down of its closest value eg 0.7 -> 0.0)
a,b=1.5,3
c=a//b
print(c)
print(type(c))

#7 - Floor gives closest integer which is lesser than or equal to float value 
#Result of a//b is equal to floor(a/b)

a,b=12,5
v=12//5
print(v) 

a,b=-12,5
c=a//b
print(c)

a,b=12,-5
c=a//b
print(c)

#8 - remainder is negatve when denominator is negative


'''+/+ = +ve
-/- = -ve 
+/- = -ve
-/+ = +ve '''

a,b=12,3
c=a/b
print(c)

a,b=-12,-3
c=a/b
print(c)

a,b=12,-3
c=a/b
print(c)

a,b=-12,3
c=a/b
print(c)
