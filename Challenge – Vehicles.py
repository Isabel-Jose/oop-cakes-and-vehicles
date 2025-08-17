
class Vehicle:
    def move(self):              
        pass                     


class Car(Vehicle):
    def move(self):              
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):              
        print("Flying ✈️")


car = Car()
plane = Plane()


for v in [car, plane]:          
    v.move()                    
