# data=f.read()                 reads entire file 
# data=f.readline()            reads one line at a time 
# r+                           read + overwrite (pointer is at start )(no truncate 
# w+                           write + overwrie ()
with open(r"C:\Users\ABDUL AZIZ\OneDrive\Documents\python\Day 11\File Input and Output\demo.txt","w") as f:
    f.write("Helllo I am Aziz \nI am a Computer Science Student")