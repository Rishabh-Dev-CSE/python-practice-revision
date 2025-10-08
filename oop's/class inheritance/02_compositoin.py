# class compositon that means (class ke andar class banana)

class A:
    def __init__(self):
        print("class A is created ")

class B:
    def __init__(self):
        self.a_object = A()
    
    def show(self):
        print("A class method called ")

