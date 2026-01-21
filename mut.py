""" Note 
slicing kora mane copy kora  & new reference create kore
"""
import json
x =  [1,2,3]
y = x
#print(f"value of x: {x}")
#print(f"value of y: {y}")
x[0]= 66
#print(f"value of x: {x}")
#print(f"value of y: {y}")

m = [1,2,3]
n = m
n =[1,2,3]
#print(f"value of n: {n}")
#print(f"value of m: {m}")
m[0] = 55
#print(f"value of n: {n}")
def fun():
  with open('data.txt','r') as file:
   r =   json.load(file)
   print(r)  

l1 = [1,2,3]
l2 = l1
l1= [1,2,3]
l1[0] = 33
print(l2)