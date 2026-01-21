def add(a,b):
 return a*b
#print(add(5,'gd'))

#return multiple things from funtion
def multi(a,b):
  sam= a+b 
  multu = a * b 
 # return sam,multu
  return {sam,multu}
#sam,multu = multi(5,6)
sam = multi(5,6)

#lambda function
cube = lambda a:a**2
#print(cube(5))

# *args parameter = take unlinited parameter
def argument(*args):
  print(args)
  return sum(args)
#print(argument(1,2,3,4))
def print_kwargs(**kwargs):
   print(kwargs)
print_kwargs(name='Hasan',age=20)
#generator function
def generator(n):
 for i in range(2,n+1,2):
   yield i 
#res = generator(10)
#print(next(res))
#print(next(res))

for res in generator(10):
  #print(res)
  pass

