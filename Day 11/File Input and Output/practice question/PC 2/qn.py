## WAF to find which line of the file does the word "learning " occur first 
## print -1 if wprd not found 
## from a dile containing numbers separated by comma,print the count of even numbers

with open(r"C:\Users\ABDUL AZIZ\OneDrive\Documents\python\Day 11\File Input and Output\practice question\PC 2\practice.txt","w") as f:
    f.write("Hi everyone\nwe are learning File I/Ousing pyhton.\nI like programming in pyhton.")

def find_line():
    word="learning"
    data=True
    linecount=1
    with open(r"Day 11/File Input and Output/practice question/PC 2/practice.txt","r") as f:
        while data:
            data=f.readline()
            if (word in data):
                print("Found in line",linecount)
                return 
            linecount+=1
    return -1
find_line()