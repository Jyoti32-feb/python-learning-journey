# f=open("practise.txt",'r')
# #print(f.read()) read entire file , cursor goes to at the end of file after complete file reading
# # print(f.read(10))# we can pass the characater value cursor at the next unread char
# # print(f.readline())#read line by line cursor at the new line
#
#
# f.close()
import os

# f=open("practise.txt","r+") -> we can read or write so when cursor at the beginning i write some string that replaces the existing one then after writing read the file data where cursor remain
# f.write("\n hey i am curious about progamming")
# print(f.read())
# f.close()

# f=open("practise.txt","w")# write mode truncate the file and return new data
# f.write("hello world")
# # print(f.read())
# f.close()

# f=open("practise.txt","w+")
#
# f.write("lets learn something new about progamming ...\n intrested in js so lets learn later move to react js and then node js\n finally express js and now complete mern will be covered")
#
# f.close(
# )

# f=open("practise.txt","a")
# f.write("\n excited learn java ")
# f.close()

# with open("practise.txt","r") as f:
#     print(f.read()) closes the file automatically

# with open("demo.txt","x") as file:
#     file.write("Hello World") in x mode if file  is not present then it create new file

#os.remove("demo.txt")#deleting a file

# def change_keyword(filename):
#     file = open(filename,"r")
#     content = file.read()
#     content=content.replace("js","javascript")
#     file.close()
#
#     with open(filename,"w") as f:
#         f.write(content)
#
#
#
# change_keyword("practise.txt")
#
# with open("practise.txt","r") as f:
#     content = f.read()
#     print(content)
#
# print(content.__contains__("learn")
# )

# with open("practise.txt","r")as file:
#     data=file.read()
#     if(data.find("learning")):
#         print("found")
#
#     else:
#         print("not found")

# line=1
# with open("practise.txt","r") as f:
#     data=True
#     word="learn"
#     while data:
#         data=f.readline()
#
#         if(word in data):
#             print(line)
#             break
#
#         line+=1


with open("practise.txt","r") as f:
    content = f.read()
    list = content.split(",")

for item in list:
    if(int(item)%2==0):
        print(item)