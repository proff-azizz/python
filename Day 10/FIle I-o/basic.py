## python can be used to perform operations on a file (read and write data)
## Types of all files 
"""
1. Text files : .txt .docx .log etc
2. Binary files : .mp4 .mov .png .jpeg etc

Open,read and close file
we have to open a file before reading or writin g
f=open("file_name","mode")
data=f.read()
f.close()

Character                     Meaning
1.'r'                  open for reading(default)
2.'w'                  open for writing,truncating(overwrite) the first file
3.'x'                  create a new file and open it for working
4.'a'                  open for writing,appending to the end of the file if it exists 
5.'b'                  binary mode
6.'t'                  text mode (default mode)
7.'+'                  open a disk file for updating (reading and writing)
"""