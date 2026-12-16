#slicing refers to accessing parts of a string 
# syntax str[starting_index:Ending_index] but ending index is not including
str="Let's Learn python"
dis1=str[0:4]
dis2=str[:6]
dis3=str[0:]
dis4=str[:len(str)]
print(dis1,dis2, dis3, dis4,sep="\n")