#Explane the purpose of with open(...) as f : 

file = open("text.html", "r")
# print(file.read())

print(file.closed)
print("----------------------")
file.close()

print(file.closed)




with open('text.html') as f : 
        # print(f.read())
        print(f.closed)


print(f.closed)


'''
when we select a file without with open(...) as f : it's not sure selected file closed or not ,when we open a file using with it will close the file atomatice 
'''