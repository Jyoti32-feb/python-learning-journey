def print_hello():
    print("hello world")
out=print_hello()
print(out)#none -not return anything

def sum(a,b):
    return a+b
print(sum(3,4))

def avg(a,b,c):
    return (a+b+c)/3
print(avg(1,2,3))

# def fun(a,b=2):
#     print(a+b)
# print(fun(4)) default parameter from end to start

city=["pune","mumbai","jaipur","udaypur"]
heroes=["shaktiman","sharulkh","salman","shahid","hritik","aamir"]

# def callength(list):
#     return len(list)
# print(callength(heroes))
# print(callength(city))

# n=int(input("enter no."))
#
#
# def cal_fact(n):
#     fact=1
#     for i in range(1,n+1):
#         fact=fact*i
#         print(fact)
#
# cal_fact(n)
#
# def convert(inr):
#     return inr/100
# print(convert(100))
#
# def print_odd_even(n):
#     if n%2==0:
#         print(n,"is odd")
#     else:
#         print(n,"is even")
#
# print_odd_even(5)

# def rec(n):
#     print(n)
#     if(n==0):
#         return
#     else:
#         rec(n-1)
#         print(n)
#
# n=int(input("enter no."))
# rec(n)

# def rec_fact(num):
#     if num == 1 or num == 0:
#         return 1
#     else:
#         return num*rec_fact(num-1)
#
#
# print(rec_fact(5))

# def rec_sum(num):
#     if num==0:
#         return 0
#     return num+rec_sum(num-1)
#
# print(rec_sum(5))

namelist=["pune","mumbai","jaipur","udaypur"]

def print_list(list,index):
    if(len(list)==index):
        return
    print(list[index])
    print_list(list,index+1)

print_list(namelist,0)