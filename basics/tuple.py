tuple1 = (1,2,3,4,5,6,7,8,9)
# print(tuple1)
# print(type(tuple1))
# print(tuple1[0])
# #tuple1[3]="jyoti"
# print(tuple1)
# print(len(tuple1))
# print(tuple1[2:])
# print(tuple1[:2])
# print(tuple1[:])

# tup=(1)
# print(type(tup))
#
# tup1=(1,)
# print(type(tup1))
#
# tuple2=(1,1,11,11,)
# print(tuple2.count(1))


# list=[]
# for i in range(0,3):
#     name = input("Enter your favourite movie name")
#     list.append(name)
#
# print(list)

list1=[1,2,3,2,1]
list1copy=list1.copy()
list1copy.reverse()
if list1==list1copy:
    print("palindrome")
else:
    print("not palindrome")

tuplestr=("c","D","A","A","B","B","A")
tuplestr=tuplestr[::-1]