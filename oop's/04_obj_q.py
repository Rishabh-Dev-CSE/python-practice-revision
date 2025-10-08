class Programmer:
        company = "Microsoft"

        def __init__(self, name , salary, pin):
                self.name = name 
                self.salary  = salary
                self.pin = pin
                print("Programmer info")

r = Programmer("Rishabh" , 10000, 209502)
print('name , salary , pin , company')
print(r.name, r.salary, r.pin , r.company)
