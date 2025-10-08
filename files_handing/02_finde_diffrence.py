# What’s the difference between 'r', 'w', 'a' modes in the open() function?
data = "How are you Rishabh \n"
with open("test.txt", 'a') as file:
    file.write(data)

with open('test.txt',"r") as file:
    content = file.read()
    if (content == ""):
        print('blank file')
    else:
        print(content)
