import sys
import time
#a = float(input('Enter your number: '))
#b = float(input('Enter your number: '))
try:
 # div = a /b
#  print(di)
 pass
except (ZeroDivisionError,NameError) as obj:
 # print(obj)
  pass
  #print('Divide by zero is not possible')
else:
  #print(di)
  pass
#print('rest of the code')

""" print exception info """
# a = float(input('Enter your number: '))
# b = float(input('Enter your number: '))
# try:
#  div = a /b
#  print(div)
#  
# except Exception as obj:
#print(obj)
#   print(obj.__class__)
#   print(sys.exc_info()[0])
#   print(sys.exc_info()[1])
#   #print('Divide by zero is not possible')


""" raise keyword """
# try:
#  a =   float(input('Enter your number: '))
#  if a < 0:
#    raise ValueError('Invalid age')
#  
# except ValueError as obj:
#   print(obj)
  
  
""" user defined exception """
# class OwnException(Exception):
#   def __init__(self):
#     print("Age cant be less than 5")
# 
# try:
#   a = int(input('Enter the number: '))
#   if a <= 5:
#     raise OwnException
#   print('You are eligible')
# except Exception as obj:
#   print(obj)
class BalanceError(Exception):
  pass
class AttemptExceptionError(Exception):
  pass
attepmts = 1
def withdraw():
  global attepmts
  balance = 10000
  password = 1234
  pin = int(input('Enter your pin: '))
  if password == pin:
    try:
      amount = float(input('Enter your amount: '))
      temp = balance - amount
      if temp < 1000 :
        raise BalanceError('Insufficient Balance')
      balance = balance - amount
      
      print(f"Your {amount}tk withdrawal is successful")
      print(f"Your remaining balance is {balance}tk")
    except Exception as obj:
      print(obj)
  else:
    again_input = input('Your pin is incorrect.Do you want to continue (y/n): ')
    if again_input.lower() == 'y':
      attepmts += 1
      print(attepmts)
      try:
        if attepmts == 4 :
          raise AttemptExceptionError('Too many attepmt. Your account is blocked for 3 minutes')
      except Exception as obj:
       print(obj)
       time.sleep(60)
      else:
        withdraw()
    else:
      print('Thank you')
      return
    
#withdraw()

""" customize traceback info 
iterpreter first call sys.excepthook(exception_class,exception_instance/value,traceback_obj)
"""
def format_traceback(exc_type,exc_value,exc_traceback):
 # print('something went wrong')
  print(exc_type)
  print(exc_value)
  #print(tuple(exc_traceback))
  print(list(exc_traceback))
  
def display():
  print(1 + 'hello')
sys.excepthook = format_traceback
display()