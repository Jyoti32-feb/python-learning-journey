numbers={12,14,141,1,1,1,2,3,1}
print(numbers)
print(type(numbers))
print(len(numbers))
numbers1={}#class dict
print(type(numbers1))

number2=set()
print(type(number2))
number2.add(("jyoti","pathade"))
#number2.add({1,1,2}) we can not insert mutable element in set like set in set ,  dict,list
number2.add(22.22)
number2.add(22)
number2.add("22")
#number2.add([122,21,31])
number2.update([12,21])#treat as multiple element not a listr
print(number2)
#number2.remove("jyoti")#geneerate key error if absent but in this case pass complete tuple to remove
number2.remove(("jyoti","pathade"))
print(number2)
number2.discard("jyoti")#remove element but does not generate an error when not present

num1={1,2,3,4,5,6,7,8,9,10}
num2={1,2,3,4,11,12,13,14,15}
print(num1.union(num2))#unque element in both set
print(num1.intersection(num2))#commom element in both set
print(num1.difference(num2))#present in num1 but not in num2
print(num1.symmetric_difference(num2))#exclude common element and return non common element in both set