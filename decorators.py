""" Decorator takes a function as a parameter and return a function
=> class and function are always callable object
=> 
Isinstant method in python
isinstance() Function
The isinstance() function takes two arguments: the object you want to check and the class (or a tuple of classes) you want to check against. It returns True if the object is an instance of the specified class or classes, and False otherwise.


isinstance(object, classinfo)
object: The object you want to check.
classinfo: A class, type, or a tuple of classes and types.

# Example of using isinstance
class Animal:
  pass

class Dog(Animal):
    pass

dog = Dog()

# Check if dog is an instance of Dog
print(isinstance(dog, Dog))  # Output: True

# Check if dog is an instance of Animal
print(isinstance(dog, Animal))  # Output: True

# Check if dog is an instance of a different class
print(isinstance(dog, str))  # Output: False

# Check against multiple classes
print(isinstance(dog, (str, Animal)))  # Output: True


The any() function in Python is a built-in function that checks if any element in an iterable (like a list, tuple, or set) is True. It returns True if at least one element is True, and False if all elements are False or if the iterable is empty.
numbers = [0, 0, 1, 0]
result = any(numbers)
print(result)  # Output: True (because of the 1)
"""

import time
"""def timer(func):
  def wrapper(*args,**kwargs):
    start = time.time()
    result = func(*args,**kwargs)
    end = time.time()
    print(f"{func.__name__} ran in {start - end} time")
    return result
  return wrapper

@timer
def example_fun(n):
  time.sleep(n)
#example_fun(2)

def debug(fun):
  def wrapper(*args,**kwargs):
    args_value = ', '.join(str(arg) for arg in args)
    keyword_value = ', '.join(f"{k }={ v}" for k,v in kwargs.items())
    print(f"function calling {fun.__name__} with args {args_value} and keyword args {keyword_value}")
    return fun(*args,**kwargs)
  return wrapper
  
@debug
def greet(arg1,arg2):
  print(f"{arg1}! {arg2}")
#greet("Good Morning",arg2="Evan")

def cache(func):
  cache_value ={}
  print('outer fun cache value: ', cache_value)
  def wrapper(*args):
    print('args: ',args)
    if args in cache_value:
      return cache_value[args]
    result = func(*args)
    cache_value[args] = result
    return result
  return wrapper
@cache
def long_time_execution(a,b):
  time.sleep(5)
  return a + b
print(long_time_execution(5,6))
print(long_time_execution(5,6))"""

def decor(fun):
  def wrapper():
    fun()
    print('Hello from wrapper')
  return wrapper
@decor
def greeting():
  print('Hello')
  
#wrapper = decor(greeting)
#wrapper()
#greeting()

def decorate(fun):
  def wrapper():
    result = fun()
    num3 = float(input('Enter your number: '))
    result = result +  num3
    return result 
  return wrapper
@decorate
def addition():
  num1 = float(input('Enter you number: '))
  num2 = float(input('Enter you number: '))
  result = num1 + num2
  return result

#result = addition()
#print(result)


""" Multiple Decorator """
def decor1(fun):
  def inner():
    
    return fun().upper()
  return inner
def decor2(fun):
  def inner():
    return fun().split()
  return inner

@decor2
@decor1
def fullname():
  first_name = input('Enter your first name: ')
  last_name = input('Enter your last name: ')
  fullname = first_name +" "+ last_name
  return fullname
  
#get_name = decor2(decor1(fullname))
#print(fullname())

""" One Decorator for multiple function """

def div_decor(fun):
  def inner(*args):
    for nums in args[1:]:
      if nums == 0:
        return 'can\'t divide by 0'
    
    return fun(*args)
  return inner
#@div_decor  
def div1(num1,num2):
  #num1 = float(input("Enter your 1st number: "))
 # num2 = float(input("Enter your 2nd number: "))
  return num1/num2
  
"""res = div_decor(div1)
print(res(25,5))"""
#print(div1(10,0))

""" class decorator """
class Decorator1():
  def __init__(self,fun):
    self.fun = fun
  def __call__(self,a,b):
    res = self.fun(a,b)
    return res ** 2
    
@Decorator1
def add(a,b):
  return a + b
#add = Decorator(add)
#print(add(2,5)) 
#print(add(2,3))
#print(add(2,3))

print(isinstance(1,int))

class Decorator2():
  def __init__(self,fun):
    self.fun= fun
  def __call__(self,*args):
   if any([isinstance(num,str) for num in args]):
     raise TypeError('Can not pass string as arguments')
   else:
     return self.fun(*args)
@Decorator2
def summiation(*args):
  sum1 = 0
  for num in args:
    sum1 = sum1 + num
  return sum1
print(summiation(5,'5',5))