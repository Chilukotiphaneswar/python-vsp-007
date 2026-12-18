'''
#A Constructor ---> is used to automatically initialize and objects's
#Attributes and the set up its Initial State the moment it is created
#From the Class ---> we are gonna use by  __init_()
#To Have Running Automatic Setup Tasks,Reducing Repetitive Code...
class Students:
    """Student Details of PFS--VSP--007"""
    batch = "PFS--VSP--007" #Class attribute
    def __init__(self,name,age,place):
        self.name = name
        self.age = age
        self.place = place
    def display_details(self):
        print(f"Student name is {self.name}")
        print(f"Student is from {self.place} and age is {self.age}")
#Create the Object
st1 = Students("phaneswar",21,"vizag")
print(st1.name,st1.age,st1.place)
st1.display_details()
st2=Students("vijay",24,"hyd")
print(st2.name,st2.age,st2.place)
'''
#type of methods  -->Instance Methods
#instance methods work with instance attributes (self)
#inside a class that operates on a specific object(instance of a cleans)
#All methods below constructor -->instance methods
#while (__init__()) -->sets up an object creation,instance
#Methods define what that object can do afterwards
'''
class BankAccount:
    """Understand the usage Instance methods"""
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance
    #Instance Methods
    def deposit(self,amount):
        if amount <=0:
            raise ValueError("Deposit cannot be negative")
        self.balance += amount
    def withdraw(self,amount):
        if amount > self.balance:
            raise ValueError("Insufficient Funds")
        self.balance -= amount
    def Summary(self):
        return f"{self.owner}:{self.balance}"
user1 = BankAccount("vijay",20000)
print(user1.Summary())
#print(user1.withdraw(25000))
#print(user1.summary())
user1.deposit(100)
print(user1.Summary())
print(user1.withdraw(500))
print(user1.Summary())


#ClassMethods--> we need to use @classmethod,work with
#Class attributes using cls.i is bounded to the class rather
#than instance,we use cls as its first parameter

class Product:
    discount = 10 #class attribute
    @classmethod
    def set_discount(cls,new_discount):
        cls.discount = new_discount  #modifying the class attribye
print(Product.discount)
print(Product.set_discount(15))
print(Product.discount) 


#Staticmethods -->it is a funcation placed inside a class
#for organization that receives neither self not cls automatically
#plain module level funcation,it is mainly used for formal and rule
#checks,small calculations-->@staticmenthod

class Product:
    @staticmethod
    def is_expensive(price):
        return price > 30000
print(Product.is_expensive(20000))
print(Product.is_expensive(50000))

'''

#caseStudy --> Ecommerce Product class with attributes and methods
class Product:
    discount = 5
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    def apply_discount(self):
        """Instance method"""
        self.price -= self.price * (self.discount/100)
    @classmethod
    def update_discount(cls,new_discount):
        """class method:update discount for all products"""
        cls.discount = new_discount
    @staticmethod
    def is_available(quantity):
        """Static Method:checks if product is available"""
        return quantity > 0
#creating product instances
p1 = Product("laptop",50000,10)
p2 = Product("Phone",20000,5)
print(p1.__dict__)
#apply discount
p1.apply_discount()
print(p1.price)
print(p1.__dict__)
#update discount
Product.update_discount(10)
p2.apply_discount()
print(p2.price)
print(p2.__dict__)
#check product quantity
print(Product.is_available(p1.quantity))

