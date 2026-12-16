## set methods 
set1={1,2,3,4}
set2={1,2,2,2,3}
set3={5,6,7,8,9}
set1.add(5)    #adds an element
print(set1) 
set2.remove(2)  #removes an element
print(set2)
set3.clear()    # empties the set
print(set3)
set1.pop()      #removes a random value
print(set1)
print(set1.union(set2))    #combines both set values and returns new
print(set1.intersection(set2)) #combines common values and returns new
