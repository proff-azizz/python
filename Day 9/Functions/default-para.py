## this is an example of default parameter of a function 
def calc_prod(a=1,b=1): ## you can store any value in parameter so that if an user does not use   ## any argument it calculates the default parameter given 
     prod=a*b
     return prod                     
print(calc_prod()) 



def add(a,b=0):    ## we can do this but we cant do add(a=0,b) we must use default parameter from last 
     add=a+b
     return add
print(add(3))
     