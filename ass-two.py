# Create a program that includes animals or vehicles with the same action (like move()). 
# However, make each class define move() differently 
# (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).
                                                                                                                                           
class Plane:
    def move(self):
        return "flying"


class Car:
   def move(self):
        return "Driving"
   

car = Car();
plane = Plane();

print(car.move());
print(plane.move());
