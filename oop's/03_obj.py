class Calculator :
     
    def __init__(self, n):
          self.n = n
    
    def squire(self):
        print(f"The number suquire is {self.n * self.n}")
    
    def cube(self):
        print(f"The number suquire is {self.n * self.n * self.n}")

    def squireRoot(self):
        print(f"The number suquire is {self.n**0.5}")

c = Calculator(5)
c.squire()
c.cube()
c.squireRoot()