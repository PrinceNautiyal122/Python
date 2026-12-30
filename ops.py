# class car:
#     color="blue"
#     brand="mercedes"

# car1=car()
# print(car1.color)
# print(car1.brand)
# 
# class student:
#     name="karan"
#DEFAULT CONSTRUCTOR
#     def __init__(self):
#         print("adding new student in Database")

# s1=student()
# print(s1)

# class student:
#     college_name = "ABC college"  # class attribute

#     def __init__(self, name, marks):   # parameterized constructor
#         self.name = name               # object attribute>class attribute if same name
#         self.marks = marks
#         print("adding new student in Database")

#     def welcome(self):
#         print("welcome student", self.name)

#     @staticmethod
#     def hello():
#         print("hello")

# s1 = student("arjun", 97)
# print(s1.name, s1.marks)
# s1.welcome()
# s1.hello()
#PRACTICE QUESTION 
# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

#     def get_avg(self):
#         sum=0
#         for val in self.marks:
#             sum+=val
#         print("hi",self.name,"your avg score is :",sum/3)
# s1=Student("tony stark",[99,98,97])
# s1.get_avg()

# 
# #Abstraction              
# class Car:
#     def __init__(self):
#         self.acc=False
#         self.brk=False
#         self.clutch=False

#     def start(self):
#         self.clutch=True
#         self.acc=True
#         print("car started..")

# car1=Car()
# car1.start()

#Practice question

#PRIVATE(Encapsulation)
# class Account:
#     def __init__(self, acc_no, acc_pass):
#         self.acc_no = acc_no
#         self.__acc_pass = acc_pass #private 
        
#     def __hello(self):
#         print("HEllo person")    

# acc1 = Account(345, "abcd")
# print(acc1.acc_no)
# print(acc1.acc_pass) It give error
# # print(acc1.__hello())


#Multilevel inheritance 
# class Car:
#     @staticmethod
#     def start():
#         print("car started..")

#     @staticmethod
#     def stop():
#         print("car stopped")


# class Toyotacar(Car):
#     def __init__(self, brand):
#         self.brand = brand


# class Fortuner(Toyotacar):
#     def __init__(self, brand, fuel_type):
# #super().__init__(brand)   # call parent constructor
#         self.brand=brand
#         self.fuel_type = fuel_type


# car1 = Fortuner("Toyota", "Diesel")
# car1.start()
# car1.stop()

# print(car1.brand)
# print(car1.fuel_type)
 

#Multiple inheritance
# class A:
#     varA="welcome to class A"

# class B:
#     varB="welcome to class B"

# class C(A,B):
#     varC="welcome to class C"

# c1=C()
# print(c1.varC)
# print(c1.varB)
# print(c1.varA)


# class person:
#     name="anonymous"

#     @classmethod
#     def changname(cls,name):
#         cls.name=name    

# p1=person()
# p1.changname("rahul kumar")
# print(p1.name)
# print(person.name)

# class student:
#     def __init__(self,phy,chem,math):
#         self.phy=phy
#         self.chem=chem
#         self.math=math

#     @PROPERTY METHOD reflect in everry change
#     def percentage(self):
#         return str((self.phy+self.chem+self.math)/3)+"%" 

# stu1=student(98,97,98)
# print(stu1.percentage)

# stu1.phy=88
# print(stu1.percentage)


# class complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img

#     def shownumber(self):
#         print(self.real,"i+",self.img,"j")    

#     #dundun function  
#     def __add__(self,num2):
#         newReal=self.real+num2.real
#         newimg=self.img+num2.img
#         return complex(newReal,newimg)

    
#     def __sub__(self,num2):
#         newReal=self.real-num2.real
#         newimg=self.img-num2.img
#         return complex(newReal,newimg)  

# num1=complex(1,3)
# num1.shownumber()

# num2=complex(3,4)
# num2.shownumber()

# num3=num1+num2
# num3.shownumber()



class Employee:
    def __init__(self,role,dept,salary):
        self.role=role
        self.dept=dept
        self.salary=salary

    def showdetails(self):
        print("role =",self.role)
        print("dept =",self.dept)
        print("salary =",self.salary)

class Engineer(Employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        super().__init__("Engineer","IT","75,000")
e1=Employee("accountant","Finanace","60,000")
e1=Engineer("ELon Musk",40)
e1.showdetails()  

# class Order:
#     def __init__(self,item,price):
#         self.item=item
#         self.price=price

#     def __gt__(self,odr2):
#         return self.price>odr2.price   

# odr1=Order("chips",20)
# ord2=Order("tea",15)

# print(odr1>odr2)
