student={
    "name":"Aziz",
    "Roll.no":21,
    "stream":"BIT",
    "marks": {
        "programming in C":10,
        "Fundamentals of IT":20,
        "Mathematics":1
    }
}
print(student["marks"]["Fundamentals of IT"])
print(list(student["name"]))
print(type(list(student["name"])))     ## To check the type if it is converted to list or not 
print(tuple(student["marks"]))
print(type(list(student["marks"])))   ## TO check the type of the dictionary i converted 
print(student["marks"]["programming in C"])