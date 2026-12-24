# To find the even number from a file 

import os
with open(r"C:\Users\ABDUL AZIZ\OneDrive\Documents\python\Day 11\File Input and Output\practice question\PC 3\text.txt","w") as f:
    f.write("1,2,3,45,67,98,66,56,45,22")
    
def count_even():
    with open(r"Day 11/File Input and Output/practice question/PC 3/text.txt","r") as f:
        data=f.read()
        count=0
        data_list=data.split(",")
        for element in data_list:
            element=int(element)
            
            if(element%2==0):
                count+=1
        return count


print(count_even())
# os.remove(r"Day 11/File Input and Output/practice question/PC 3/text.txt")
## deletes the file 