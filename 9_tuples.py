#tuples are used to store multiple items in a single variable..
# tuple are immutable you cannot change tuple..
number = (1, 2,3,4)

print(number[0])
print(number[1])
print(number[2])
print(number[3])

#single element tuple (any number ke bad ,)_...
single =(1,)
print(single)

#tuple methods...
items = ["apple","banana","cherry","papaya","kela"]

print(items[-2])
print(len(items))
print(items.count("apple"))
print(items.index("banana"))

list_1 = list(items)#this method are change tuole to list items...
print(list_1)

tuple1=(1,2,3)#joining tuple method combine two or more tuples into one tuple...
tuple2=(4,5,6)
result=tuple1+tuple2
print(result)

