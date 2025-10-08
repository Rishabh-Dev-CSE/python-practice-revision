# Booking a trian ticket 

class Train :

    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f'{self.trainNo} , from {fro} to {to} passed')
    
    def status(self , fro , to):
        print(f'ticket is booked train {self.trainNo} , from {fro} to {to} successfully')


t = Train(503232)
t.book("kanpur","delhi")

# t.status("kanpur", "delhi")


    