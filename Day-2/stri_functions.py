str="aziz"
func1=str.endswith("iz") #returns true if string ends with substring (az) in this case otherwise false
func2=str.capitalize()   #Capitalize the initial string
func3=str.replace("aziz","bro") #replaces the old word with new one ("old","new")
func4=str.find("z")      #Count the index and mention the number at which position it 1st appear
func5=str.count("z")     #Counts the occurence of substring
print(func1,func2,func3,func4,func5,sep="\n") #sep="\n" gives the word a seperation of 1 line 
