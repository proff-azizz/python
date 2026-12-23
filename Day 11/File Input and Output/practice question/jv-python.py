# 1. WAF that replace all occurrences of “java” with “python” in above file.
with open(r"C:\Users\ABDUL AZIZ\OneDrive\Documents\python\Day 11\File Input and Output\practice question\practice.txt","r") as f:
    data=f.read()
    new_data=data.replace("Java","pyhton")
    print(new_data)
with open(r"C:\Users\ABDUL AZIZ\OneDrive\Documents\python\Day 11\File Input and Output\practice question\practice.txt","w") as f:
    f.write(new_data)