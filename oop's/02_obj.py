class Employee:
    salary = 10000
    language = "python"

    def getInfo(self):
        print(f'user informations ({self.name}, {self.salary}, {self.language})')
      
    def updateSalary(self,newSalary):
       print("updated salary")
       return self.salary * newSalary
    
    @staticmethod #decorator
    def greet():
        print("Hello Rishabh Kaise ho aap")

    def __init__(self):
            print("Hello i'm a thunder method (also call me constructer !), i have one feture don't need to call me ")

newSalary = 2
obj= Employee()
print(obj.updateSalary(newSalary))
obj.name = "Rishabh"
obj.getInfo()
obj.greet()

