tea_varities = ['Masala', 'Green', 'Black', 'White']

##tea_varities = []
#tea_varities [1:2]= ['Malai','Cold-tea','Olong tea']
#tea_varities.append('Oranhe Tea')
"""tea_varities_copy = tea_varities
tea_varities.pop()
tea_varities_copy.append('Orange')"""
tea_varities_copy = tea_varities.copy()
tea_varities.pop()
tea_varities_copy.append('Orange')
#print(tea_varities_copy)
#print(tea_varities)
""" tea_varities_copy = tea_varities means same reference in two variables(tea_varities,tea_varities_copy)
  tea_varities_copy = tea_varities.copy() means tea_varities memory reference in tea_varities_copy but tea_varities_copy memory reference is different """

"""if 'White' in tea_varities:
  print(' I have White tea')
else:
  print('I didnt have White')"""

"""  #remove last element of the list
tea_varities.pop()
#print(tea_varities)


#remove any element of the list
#tea_varities.remove('Malai')
#print(tea_varities)

#add element in the list at any position: insert(position index, value)
tea_varities.insert(1,'Holdi cha')
tea_varities_copy = tea_varities.copy()
#print(tea_varities)
#print(tea_varities_copy)
tea_varities_copy.pop()
tea_varities_copy.append('Chili tea')
#print(tea_varities)
#print(tea_varities_copy)

#list comprehension
squared_num = [x**2 for x in range(6)]
#print(squared_num)

cube_num = [x**3 for x in range(6)]
#print(cube_num)
"""




""" Tuples """
tea = ("Masala","Malai","Orange")
#print(len(tea))
#print(tea[1])
more_tea = ("Olong","Lemon",'Chili')
all_tea = tea + more_tea
#print(all_tea)
if 'Olong' in more_tea:
 # print('I have olong tea')
  pass
""" destructuring tuples"""
(masala,maalai,orange) = tea 

cubs = []
for x in [2,3,1]:
  for y in [3,1,4]:
    if x != y:
      cubs.append((x,y))

tupple= [(x,y) for x in [1,2,3] for y in [3,1,4] if x != y]
print(tupple.__sizeof__())

#walrus opertor 
""" first caculate then compare"""
#if (n := len([2,3,4,5]) > 3):
if (n := 7+2 > 3):
  print('len is greater than 3')
  
dicts = {'a':'ab'}
if dicts.__contains__('a'):
  print('its okey')