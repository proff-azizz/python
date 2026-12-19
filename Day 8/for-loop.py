## loops are used for sequential traversal for traversing lists,string,string,tuples etc
list=[1,2,3,4]
for element in list:
    print(list)
else:              
#We use else with a loop when we want to execute a particular
# block of code after the loop finishes successfully.

# If a break statement is encountered, the loop terminates
# immediately and the else block is not executed.

# If the loop completes all its iterations without break,
# the else block executes.
    print("END")



# Example
# 1. Without break:
# for i in range(5):  
#   print(i)else:   
#    print("Loop completed")


# Output:
# 0
# 1
# 2
# 3
# 4
# Loop completed


# 2. With break:
# for i in range(5):    
# if i == 3:        
#   break    
#    print(i)
# else:    
#   print("Loop completed")


# Output:
# 0
# 1
# 2