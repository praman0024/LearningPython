#dictionaries items are order ,changable ,and do not allow duplicates..
student = {
    "name":"praman",
    "city":"mirzapur",
    "company":"vipro"
}
print(student)
#Dictionaries methods...
print(student.get("nwmmmee"))#get method are not give error he give a in the place of error is non_...

student["city"]="UP"#update method any thing you update u can change the value...
print(student)

#student.pop("name")#pop method are remove the any items...
#print(student)

student["corse"] = "bca"#add item method are add any thing in your dictionaries...
print(student)

student.popitem()#remove last inserted items...
print(student)

#student.clear()#clear all items in your dictionaries....
#print(student)

student.keys()#keys method are print only main items in your dictionaries..
print(student)

student.values()#values method are get you only the main values in your dictionaries..
print(student)

#nested dictionaries can contain dictionaries...
#use to store group data..
#access using multiple keys...
