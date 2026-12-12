#Loop statements in a python Program 
print("Enter what color is traffic light")
user_input = input()
if(user_input=="red"):
    print("You are supposed to stop")
elif(user_input=="yellow"):
    print("Slow Down")
elif user_input=="green":
    print("you can go")
else:
    print("Not a valid color")