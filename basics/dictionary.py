dict={
    "name":"jyoti",
    "sub":["java","c","python"],
    "dept":("it","cs"),

}
print(dict)
print(dict["name"])
dict["name"]="jay"
print(dict)
dict["age"]=23
print(dict)
dict["location"]={"name":"pune","pincode":411033}
print(dict)
print(dict["location"]["name"])
print(type(dict))

print(dict.keys())
print(dict.values())
print(dict.items())
print(dict.get("name2"))#return none when key is not found
#print(dict["name2"])#error when key not found
dict.update({"score":8.84,"name":"jyoti Pathade"})#overwrite the existingkey's value
print(dict)

print(len(dict))

print(list(dict.keys()))
print(list(dict.values()))
print(tuple(dict.keys()))
print(type(dict))
"""
dict is mutable , keys are unique ,we can use tuple as key because tuple are immutable
"""



