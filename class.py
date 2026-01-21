# to make attribute private __ should be used
# static method e self use kora jabe na 

"""
class Car:
  # class variable
  total_car= 0
  def __init__(self,brand,model):
    self.__brand= brand
    self.model = model
    Car.total_car += 1
  def get_model(self):
    return self.__brand +" !"
  def get_name(self):
    return f"{self.__brand} {self.model}"
  # polymorphism
  def fuel_type(self):
    return 'disel or petrol'
mycar= Car('Toyota','SH09')
#print(mycar.get_name)

#inheritance
class ElectricCar(Car):
  def __init__(self,brand,model,battery):
    super().__init__(brand,model)
    self.battery= battery
  def fuel_type(self):
    return 'electricity'
  #static method
  @staticmethod
  def get_general_info():
    return 'this car is future fittest for all customer'
my_electric_car = ElectricCar('Tesla','WH09',"85kvh")
#print(my_electric_car.__brand)
print(my_electric_car.fuel_type())
my_electric_car.__brand= 'suzuki'
print(my_electric_car.__model)
#class variable called
print(Car.total_car)
#static method called
print(ElectricCar.get_general_info())
"""
class Car:
  def __init__(self,brand,model):
    self.__brand = brand
    self.__model= model
  def get_brand(self):
    return self.__brand
  
  def model(self):
    return self.__model

mycar = Car('Toyota',"HS32")
#print(mycar.get_brand)

class ElectricCar(Car):
  def __init__(self,brand,model,battery):
    super().__init__(brand,model)
   
    self.battery = battery
 
new_car = ElectricCar('Lamborgini','LV20022','872KHP')
new_car.model = 'CITY'
#print(new_car.model())

""" make a object callable 
use def __call__():
"""
class Add():
  def __init__(self,a,b):
    self.a = a
    self.b = b
  def __call__(self,a,b):
    return a + b
a1 = Add(4,2)
b = Add(5,5)
print(b(55,45))
print(a1(5,7))
#print(callable(a1))