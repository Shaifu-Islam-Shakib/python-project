chai_type = {
  "Lemon":"Sour", "Malai":"Sweet","Ginger":"Zesty"
}

#print(chai_type['Lemon'])
#print(chai_type.get("Malai"))
for chai in chai_type:
#  print(chai_type[chai])
 #print(chai,chai_type[chai])
#if we want to get key and value by looop
#print("-"*30)
 for key,value in chai_type.items():
#print(key,value)
  pass

# remove item from dic:
#pop(key) = je key dibe se item remove hbe
chai_type.pop('Malai')
#print(chai_type)
#popitem() = remove last item of the dict:
chai_type.popitem()
#print(chai_type)

chai_type['Chili'] = 'Spicy'
#print(chai_type)
#del dictName[key] = delete any item
del chai_type['Lemon']
#print(chai_type)

#construct dictionary
"""keys = ['Masala','Ginger','Lemon']
default_value = 'Delicious'
new_dict = dict.fromkeys(keys, default_value)
#print(new_dict)"""

squared_num = {x:x**2 for x in range(5)}
squared_num.clear()
print(squared_num)

keys = ["Masala","Ginger","Lemon"]
values = ["Mild","threety","Sour"]
for value in values:
 new_dict = dict.fromkeys(keys,value)
# print(new_dict)