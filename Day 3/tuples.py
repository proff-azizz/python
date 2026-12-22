#Tuple is a built in data type that lets us create immutable sequences of values 

tup=(1,2,3,"Aziz")  #tup[0],tup[1]....
print(tup)
# tup[1]=34  Is not allowed we can't change a value in tuple 
tup1=() #Empty tuple
print(tup1) 
tup2=(1,) #When creating a single tuple we are supposed to give a comma if not it will treat it as an string 
print(tup2)
# print(type(tup2))
tup3=(1,2,3,4)
print(tup3)
#slicing is possible in tuple