## Write a recursive function to  print all elements in a list 
## Hint: Use list and index as parameters 
aziz=[55,22,1,4,6]
def print_list(list,idx=0):
    if(idx==len(list)):
        return
    print(list[idx],end=" ")
    print_list(list,idx+1)

print_list(aziz)
