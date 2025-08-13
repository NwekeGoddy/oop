class smartphone:
     def __init__(self, type, model):
          self.type = type
          self.model = model
          self.__battery_capacity = 555

     def charge(self):
        return f"Your {self.type}{self.model} is charging with battery capacity of {self.__battery_capacity}"
     

iPhone15 = smartphone("iPhone", 15);

print(iPhone15.charge());
print(iPhone15.model);

