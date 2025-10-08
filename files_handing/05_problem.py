# diffrence between  read(), readline(), or readlines()


#read()

# with open('text.html', 'r') as f:
#     # print(f.read())
#     content = f.read()
    
#     print(type(content))


#readline()

with open("text.html","r") as f:
    print(f.readline())
    print(type(f.readlines()))

# # #readlines()
# with open("text.html","r") as f:
#     print(f.readlines())



'''
----------read()----------------------readline()-----------------------readlines()------------------
type :-   <class 'str'>               same                                <class 'list'>
content:- it will return all   it also return first line of content          same as read() but sume
                                                                            content lines return in listformate     
            content of file
            int string formate 


'''