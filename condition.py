#practice Onw
"""age = int(input('Enter your age: '))
if age < 13:
  print('Child')
elif age < 20:
  print('Teenagers')
elif age < 60:
  print('Adults')
else: 
  print('Senior')
  """
  
  #Preject two (ticket price)
"""
age = int(input('Enter your age: '))
day = input('ticket booked for (day): ').lower()
print(day)
price = 12 if age >= 18 else 8
if day == 'wednesday':
  price = price - 2
print(f"your ticket price is ${price}")
"""
# Grade calculate project
"""
marks = float(input('Enter Your Marks: '))
def calculate_grade(marks):
  if marks > 101:
    print('Enter valid number')
    exit()
  if marks >= 80:
    grade = 'A+'
  elif marks >= 70:
    grade = 'A'
  elif marks >= 60:
    grade = 'A-'
  elif marks >= 50:
    grade = 'B'
  elif marks >= 40:
    grade = 'C'
  elif marks >= 33:
    grade = 'D'
  else:
    grade = 'F'
  return grade

print(calculate_grade(marks)) """

# find leap year
year = int(input('Enter year: '))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
  print(f"{year} is a leap year")
else:
  print(f"{year} is not a leap year")
  