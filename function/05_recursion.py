# factorail program using fuction 

# def Factorail(num):
#     if num == 0 or num == 1:
#         return 1
#     return num * Factorail(num - 1)

# num = int(input('Enter the number'))
# print(Factorail(num))


# reverse numebr function program

def reverseNumber(number, rev=0):
    if number == 0 :
        return rev
    return reverseNumber(number // 10, rev*10 + number % 10)
num = int(input("Enetr the number : "))
print(reverseNumber(num))