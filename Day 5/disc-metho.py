disc={
       "name":"Aziz",
        "roll.no":21,
        "Faculty":"BIT",
        "semester":"1st"  # Keys:values
}
print(disc.keys())   #returns all keys like name,roll.no,faculty
print(list(disc.keys()))
print(disc.values()) #returns all values 
print(tuple(disc.values()))
print(disc.items())  #returns alll (Key,value) pairs as tuples 
print(list(disc.items()))
print(disc.get("name")) # returns the keys according to values (BEst practice) also you can't print multiple values using 1 get you have to do it like 
#print(disc.get("name"), disc.get("Faculty"), disc.get("semester"))
disc.update({"Age":19}) #inserts the specified items to value
print(disc)


