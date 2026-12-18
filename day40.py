'''

#Calling Superclass constructor with arguments
class Father:
    """Father class will have some property value"""
    def __init__(self,fproperty):
        self.fproperty = fproperty
    def father_property(self):
        print(f'Father property is {self.fproperty}')
class Kid(Father):
    def __init__(self,kproperty,fproperty):
        self.kproperty = kproperty
        super().__init__(fproperty) #calling superclass constructor with attributes
    def kid_property(self):
        print(f'Kid own property is {self.kproperty}')
        print(f'Kid final property is {self.kproperty + self.fproperty}')
#val = Kid(500000)
#val.kid_property()
#g = Father(650000)
#g.father_property()
data = Kid(500000,1000000)
data.kid_property()
data.father_property()


#Now let us understand ----> Method Overriding ----> What if parent class and
#child has same instance method names,now it overrides so it avoid
#we can either change the method name or use super().method()

#Area Calculation scenarios
class Square:
    """Square Area calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x = x
    def sarea(self):
        print(f'area of square is {self.x * self.x}')
class Rectangle(Square):
    """Rectangle is childclass"""
    def __init__(self,x,y):
        super().__init__(x)
        self.y=y
    def rarea(self):
        print(f'Area of Rectangle is {self.x * self.y}')
cal = Rectangle(7,5)
print(dir(cal))
cal.rarea()
cal.sarea()

#now in above case make method names as same.......

class Square:
    """Square Area calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x = x
    def area(self):
        print(f'area of square is {self.x * self.x}')
class Rectangle(Square):
    """Rectangle is childclass"""
    def __init__(self,x,y):
        super().__init__(x)
        self.y=y
    def area(self):
        super().area() #calling superclass method
        print(f'Area of Rectangle is {self.x * self.y}')
f = Rectangle(7,8)
#f.area()
#f.area()
x,y = map(float,input("enter the values:").split(','))
result=Rectangle(x,y)
result.area()

'''

#Multiple Inheritance --> one child class acquiring properied from
#Multiple parent classes...
'''
class Baseclass1:
    pass
class Baseclass2:
    pass
class Baseclass3(Baseclass1,Baseclass2):
    pass


#Whatapp Scenario:

class Users:
    """User with simple feature"""
    def send_message(self):
        print("Sending Message")
class Notifications:
    """Usage sending notifications"""
    def notification(self):
        print("Notification sent")

class PremiumUsers(Users,Notifications):
    """Premimum User"""
    def premium(self):
        print("Accessing Premium Features")
u1 = PremiumUsers()
u1.send_message()
u1.notification()
u1.premium()

'''
#Multilevel -->One class acquires properties from another class in levelby
#level
'''
class GrandParent:
    pass
class Parent(GrandParent):
    pass
class Child(Parent):
    pass
'''

class Users:
    def make_calls(self):
        print("Making video calls")
class BusinessUsers(Users):
    def create_catalog(self):
        print("Display Catalog")
class VerifiedBusinessUsers(BusinessUsers):
    def verification_badge(self):
        print("Blue Tick Verified")
user1 = VerifiedBusinessUsers()
user1.make_calls()
user1.create_catalog()
user1.verification_badge()
user2 = BusinessUsers()
user2.create_catalog()
user2.make_calls()
