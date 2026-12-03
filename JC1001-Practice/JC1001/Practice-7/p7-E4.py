class Vehicle:
  def __init__(self,name,max_speed,mileage,capacity):
    self.name=name
    self.max_speed=max_speed
    self.mileage=mileage
    self.capacity=capacity

  def ticketPrice(self):
    return self.capacity*100

class Bus(Vehicle):
  def ticketPrice(self):
    return super().ticketPrice()+self.capacity*100*0.1

mybus=Bus("School bus",90,1000,40)
print(mybus.ticketPrice())