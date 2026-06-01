#sets are used to store multiple items in a single variable..
s1 ={1,2,3,4,5,6} 

s2 =set() #Empty set..
print(s1,s2)

#sets methods...
items = {"apple","banana","cherry","orange"}

items.add("papaya")#add method..
print(items)

items.update(["mango","peach"])
print(items)#update methods...
items.remove("apple")#error
items.discard("apple")#no error...discard method

items.pop()#pop method rendom item remove..
print(items)

print(len(items))#lenth method to finde a lenth of items..
items.clear()#clear method to all items are clear to thr column...
print(items)

#sets operations...
a = {1,2,4,5}
b = {3,4,6}
result = a.union(b)#add all the numbers in a row...
#result = a.intersection(b)#print all the same repted no.in all column...
print(result)

#frozenset in python is a set that cannot be changed after creation..
#this is immutable..
numbers = frozenset([1,2,3,4])
print(numbers)
#but you try to add any no you cannot add besaus this is immutable...
#ex..
numbers.add(5)#you get error...frozenset mrthod are not changeable..
