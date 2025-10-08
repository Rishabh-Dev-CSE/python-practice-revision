# Syntax
    # valiable := expression



#without  walrus oparetor 
n = len([1,2,3,4,5])
if n>3:
    print(f"List is too long ({n} elements)")

#with walrus oparetor 
if(n := len([1,2,3,4,5])) > 3:
    print(f"list is too long ({n} elements)")


#with while looop

# # without walrus oparetor 
# line = input("Enter: ")
# while(line != "quit"):
#     print(f"you said : {line}")
#     line = input("Enter: ")

#same code with walrus oparetor 

while (line := input("Enter : ")) != "quit":
    print(f"You said : {line}")