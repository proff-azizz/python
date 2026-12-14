list=[5,3,4,6,2,1]
list.append(9) #add the desired number/string from subfunction to the list
print(list)
list.sort()  #sorts the elements of list in ascending order 
print(list)
list.sort(reverse=True) # sorts the elements of list in descending order 
print(list)
list.reverse() #prints the elements from list in reverse order from last to first 
print(list)
list.insert(2,"Aziz") #replaces the element from the index and add a new one
print(list)

list.remove(2) #remove the first occurence of the subfunction/element in this case i.e 2
print(list)
list.pop(4)  #removes element at the index
print(list)