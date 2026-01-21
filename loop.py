#continue =  jeta te continue thakle seta skip kore continue korbe




"""numbers = [12,25,-25,-27,10,7,56,-20,-10,10,16]
sum = 0
for i in numbers:
if i > 0:
if i % 2 == 1:

sum += i
#print(f"sum is {sum}")

#problem 2
n = 20
sum_of_even = 0
for num in range(1,n+1):
if num %2 == 1:

sum_of_even += num
#print(sum_of_even)

#problem 3
nums = 3
for i in range(1,11):
if i == 5:
continue
# print(f"{nums} × {i} = {nums * i}")

#problem 4
string = 'python'
reversed_str = ''
for char in string:
# print(char + reversed_str)
reversed_str = char + reversed_str
"""
#problem 5
"""normal_str = 'shakib al hasan'
for char in normal_str:
  if normal_str.count(char) == 1:
    print(char)"""

#problem 6
"""factorial = int(input('Enter factorial number: '))
n_num = 5
while n_num > 0:
  factorial *= n_num
  n_num = n_num -1
print(f'Factorial is: {factorial}')"""

f = open('data.txt')
for line in f:
 print(line)
while True:
 line = f.readline()
 if not line: 
  break
 print(line)
 
 
"""
Python, iter() is a built-in function that is used to create an iterator from an iterable object. An iterable is any Python object that can return its elements one at a time, such as lists, tuples, strings, and dictionaries.
file manually iterable i mean iterator
"""
dic = {'a':1,"b":2}
"""
#for key in dic:
for key in dic.keys():
  print(dic[key])
  """
i = iter(dic)
#print(i.__next__())
print(next(i))