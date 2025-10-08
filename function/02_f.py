# def multiply(num1, num2):
#     solution =  f' {num1} X {num2} = { num1 * num2} '
#     return solution

# num1= int(input('Enter first number : '))
# num2 = int(input("Enter second number : "))

# res  = multiply(num1, num2)
# print(res)


# recursion function 

def reMultiply(num, num1):
    print(num)
    if num == 0 or num1 == 0 :
        return 0 
    return num +  reMultiply(num, num1-1)

print(reMultiply(3, 30))

