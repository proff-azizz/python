## Search for a numebr z in this tuple using loop:
# [1,4,9,16,25,36,49,64,81,100]
tup=(1,4,9,16,25,36,49,64,81,100)
user=int(input("Enter a number you want to search for:"))
i=0
for look in tup:
   
    if(user == look):
    
        print("Found at index",i)
    
        break
    i+=1

else:
   print("Not found")     