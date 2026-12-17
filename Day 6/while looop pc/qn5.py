## search for a number x in this tuple using loop :
# # [1,4,9,16,25,36,49,64,81,100]
tup=(1,4,9,16,25,36,49,64,81,100)
num=int(input("Which number do you want to find:"))
i=0
while i<len(tup):
    if num==tup[i]:
        print("Value found at index:",i)
        break
    i+=1
    