# f= open('test.txt')

# print(f.read())
# print("file mode is : ",f.mode)
# print("file name is : ", f.name)
# print('file is closed : ' , f.closed)
# f.close()
# print('file is closed : ' , f.closed)
# print("file name is : ", f.name)


# open a file using with staments 

with open("test.txt", 'r') as file :
    print(file.read())
    if  "Rishabh" in file:
        print('got it!')
    else:
        print("hmm! not found Rishabh")