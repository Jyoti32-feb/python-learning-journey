# class student:
#     college="moze college"
#     # def __init__(self):
#     #     pass-->non parameterized constructor
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         print(self)# self refers to the s1 object it is mandatory to pass
#
#     def welcome(self):
#         print("welcome to my college...",self.name)
#
# s1=student("James",25)
# print(s1.college)
#
# print(s1)
# print(s1.name)
# print(s1.age)
# s1.welcome()

# class student():
#     def __init__(self,name,chem,bio,phys):
#         self.name=name
#         self.chem=chem
#         self.bio=bio
#         self.phys=phys
#
#     def calc_avg(self):
#         avg=(self.chem+self.bio+self.phys)/3
#         return avg
#
# s1=student("jyoti",78,88,80)
# print(s1.calc_avg())
"""when we are not creating any constructor that time python automatically called the constructor when object is created
if class attribute name and object attribute name are same so preference is allocated to object attribute 
__init__ method used for creating the constructor in python 
self references to the object """

# class Car:
#   def __init__(self):
#       self.brand = "Toyota"
#       self.model = "Ford"
#       self.year = 1964
#       self.acc="false"
#
#   def start_car(self):
#       self.acc="true"
#       print("car started")
#
# car = Car()
# car.start_car() ---> Abstarction -hiding unnecssary detail and showing only essential functionalty to the user

class Account:
    def __init__(self,name,balance,accountno):
        self.name = name
        self.balance = balance
        self.accountno = accountno
    def account_debit(self,debit):
        if(debit<self.balance):
            self.balance -= debit
            print("account debited ....",debit)
        else:
            print("not able to withdraw...low balance")

    def account_credit(self,credit):
        self.balance += credit
        print("account credited ....",credit)

    def account_balance(self):
        print("account balance ....",self.balance)

account = Account("jyoti",10000,12345)
account.account_balance()
account.account_debit(100)
account.account_credit(200)
account.account_balance()