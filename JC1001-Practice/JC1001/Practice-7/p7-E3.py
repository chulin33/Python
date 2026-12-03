class Vehicle:
  def __init__(self,name,max_speed,mileage):
    self.name=name
    self.max_speed=max_speed
    self.mileage=mileage

  def seating_capacity(self,capacity):
    return f"The seating capacity of {self.name} is {capacity}."

class Bus(Vehicle):
  pass
  
  def seating_capacity(self,capacity=40):
    return super().seating_capacity(capacity=40)

mybus=Bus("School bus",150,333)

print(mybus.seating_capacity())