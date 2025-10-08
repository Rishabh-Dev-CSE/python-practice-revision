# write the program to read content of file line by line ?

# with open("test.txt" , "r" ) as f:
#     for line in f:
#         print(line)

# whats happens when
data = "Hello Python"
with open("test1.txt" , "a" ) as f:
        f.write(data)
        print(f.mode)
        f.mode = "r"
        print(f.mode)
        print(f.read())
        
