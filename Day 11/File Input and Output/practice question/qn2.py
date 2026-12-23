# 2. Search if the word “learning” exists in the file or not.
word="learning"
with open(r"C:\Users\ABDUL AZIZ\OneDrive\Documents\python\Day 11\File Input and Output\practice question\practice.txt","r") as f:
    data=f.read()
    if(data.find(word)!=-1):
        print("Found")
    else:
        print("Not Found")   
    