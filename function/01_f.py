# simple function 
 
# def hello(): --  function defination 
#     print("Hello rishabh")
# hello()  --  function calling


# def hello():
#     print("Have a good day rishabh")
#     return "Thankyou" # return stament 
# print(hello())

#  Function with default value get value by users

def hello(name, msg="There are no message for you hare" ):
    print(msg)
    return f"Helelo {name} Your mgs : - {msg}"


name = input('Enter Your Name')
msg = input("Enetr the rase message for your own")


if msg.strip() == "" : 
    print(hello(name))

else:
    print(hello(name, msg))

