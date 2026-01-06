# file handling

file = open("sample.txt","w") # writing on a file
file.write("Writing on a file thorough file handling")
file.close()

file = open("sample.txt","r")
print(file.read()) # reading a file
file.close()


# appending content to a file
file = open("sample.txt","a")
file.write("\n The append operation done successfully")
file.close()

file = open("sample.txt","r")
print(file.read())
file.close()

# checking the file properties
file = open("sample.txt","r")
print("File name : ",file.name)
print("Mode :",file.mode)
print("Is closed ? : ",file.closed)

file.close()
print("Is closed :",file.closed)

with open("sample.txt","r") as f:
    words = f.readline() # the readlines() reads the one line at the time
    print(words)

# opening the file using the binary mode
file = open("sample.txt","rb")
print(file.read())
file.close()

file =  open("sample.txt","w",encoding="utf-8") # 'utf-8' is used when working with the files
file.write("created using")
file.close()

file = open("sample.txt","r")
print(file.read())

