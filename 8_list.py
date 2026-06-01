#list are used to store multiple items in a single variable...

mylist = ["Apple","banana","cherry"]
print(mylist)

#simple example ..
number = (1,2,3,4,5,69)
print(number)

#Access items.. 0,1,2,...by referring to the index number..
mylist = ["appel","banana","cherry"]
print(mylist[2])

#change list items..change the value of the specific items,refer to the index number..
mylist = ["apple","cherry","banana"]
mylist[2] = "praman froots"
print(mylist)

#Append items..to add an items to the end of the list ,use the append()_ method...
mylist = ["apple","cherry","banana"]
mylist.append("papaya")
print(mylist)

#Remove specified item..the remove()_ method remove the specified items..
mylist = ["apple ","cherry","banana","papaya"]
mylist.remove("papaya")
print(mylist)

#loop through a list..you can loop through the list items by using a FOR_ loop method...
mylist = ["apple","banana","cherry","papaya"]
for x in mylist:
    print(x)

#list comprehension..without list comprehension you will have to write a for_ statement with a conditional test inside:
fruits = ["apple","banana","cherry"]
newlist = []

for x in fruits:
    newlist.append(x)
print(newlist)     

#Sort list alphanumerically..list object have short()_ METHOD will short the list numerically ,assending,by default:
mylist = [11,13,54,23,67,45,35]
mylist.sort() #you also print dessending order .sort(reverse)_..
print(mylist)

#list in python are mutable..
mylist[2] = 69
print(mylist)

#lenth method len()_you find the lenth of items....
items = ["apple","banana","cherry","papaya"]
print(len(items))

#pop method remove last item in the column but you give any commond to remove 1 then remove 1....
items = ["apple","cherry","banana","papaya"]
items.pop()
print(items)

#clear method you clear all items clear()_
items = ["apple","cherry","banana","papaya"]
items.clear()
print(items)

