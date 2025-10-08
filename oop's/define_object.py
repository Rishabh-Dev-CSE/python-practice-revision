
# simple 
class Employee:
    language =  "Py"
    salary = 1200000

obj = Employee()
# print(obj)
obj.name  = "Rishabh" # inctance variable 
frmt = ("Employee data :- {}, {}, {}").format(obj.name, obj.salary, obj.language)
print(frmt)

obj.name = "Rohan rasso"

frmt = ("Employee data :- {}, {}, {}").format(obj.name, obj.salary, obj.language)

# print(obj.name, obj.salary, obj.language)
print(frmt)
