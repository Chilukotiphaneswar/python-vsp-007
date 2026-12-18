'''

oop-->object oriented programming it is a paradigm that organizes software design around objects rather
that functions and logic...
An object is an entity which consists of
--->Attributes(data) -->Properties or Chracteristics of the object
--->Methods (behaviour) :Functions or actions that object can perform

oop Focuses on creating reusable,Scalable,Modular and maintainable code...


Feactures of 00p -->Encapsulation,Inheritance,Polymorphism and Abstraction...

syntax:
class Class_Name:
    """Doc String"""
    attributes (variables)
    .........
    .........
    def fnameself): #behaviour
        .........
        .........
        ....
obj = Class_Name()

#Wooden Chair ---> Chair as object,Class (blueprint which includes Complete Dimensions),
#Carpenter ---->User,Materials,Wood ---> Memory

#Ecommerce Platform --> Mobiles,Laptops---> Price,Features,Reviews
#we define Methods ----> Features(),Price(),Reviews()

#E-Commerce Products Class

class Product:
    """Product Class with attributes and Methods"""
    name="Laptop"
    price=65000
    quantity =3
#Methods(Functions)
    def display(self):
        print(f'product name is {self.name},price is {self.price} and \
                  Quantity is {self.quantity}')

#AN Object is an Instance of an Class
product1=Product()
print(product1)
print(product1.name,product1.price,product1.quantity)
product1.display()
product2=Product()
product2.display() #Result is same as we Have Taken Class Variables
#Modifying attributes
product2.name ="Iphone"
product2.price = 55000
product2.quantity =2
product2.display()

'''

class Product:
    """usage of class with attributes"""
    platform = "Amazon"
    def store_products(self,name,price):
        self.name = name
        self.price = price
    def display_products(self):
        print(f'Product Name is {self.name}')
        print(f'Product price is {self.price}')

Mobiles = Product()
print(dir(Mobiles))
print(Mobiles.platform)
Mobiles.store_products("Iphone",55000)
Mobiles.display_products()
Mobile2 = Product()
Mobile2.store_products("One Plus",10000)
Mobile2.display_products()
print(Mobiles.__dict__)
print(Mobile2.__dict__)
#Take dynamic data from user
for i in range(5):
    name=input("Enter the product name:")
    price = float(input("enter the price:"))
    Mobiles=Product()
    Mobiles.store_products(name,price)
    Mobiles.display_products()
    print(Mobiles.__dict__)
