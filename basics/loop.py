# i=1
# while i<=100:
#     print(i)
#     i=i+1
#

# i=100
# while i>0:
#     print(i)
#     i=i-1
#
# n=int(input("Enter Number:"))
#
# i=1
# while i<=10:
#     print(n*i)
#     i=i+1


# list=[1,4,9,16,25,36,49,64,81,100]
#
# i=0
# while i<len(list):
#     print(list[i])
#     i=i+1

# tup=(1,4,9,16,25,36,49,64,81,100)
# x=36
# i=0
# while i<len(tup):
#     if tup[i]==x:
#         print(tup[i])
#         break
#     i=i+1

# tuple=("jyoti","sakshi","rani","rythu","sharavni")
# for i in tuple:
#     print(i)

# list1=[1,2,3,4,5]
# for i in list1:
#     if (i==6):
#         print(i)
# else :
#     print("no")//print when loops complete normally not execute with break

# word="programming"
#
# for letter in word:
#     print(letter)

# for i in range(1,11):
#     print(5*i)

# num1=int(input("enter first number"))
# fact=1
# for i in range(1,num1+1):
#     fact=fact*i
# print(fact)

# str="aeiou"
# count=0
#
# for i in str:
#     if i in "aeiou":
#         count+=1
#
# print(count)

str1="python"
#print(str1[::-1]) with slicing
revstr=""
# for i in range(len(str1)-1,-1,-1):
#     revstr=revstr+str1[i]
#
# print(revstr) without slicing

listing=[10,20,30,40,50]
max=0
for i in listing:
    if i>max:
        max=i

print(max)

"""
*
**
***
****
*****"""

for i in range(1,6):
    for j in range(i):
        print("*", end=" ")

    print()

for i in range(1,6):
    pass#used as null statement when we want nothing to work or print in loop
print("hello")

num=int(input("enter a number"))
total=0
while(num>0):
    total=total+num
    num=num-1