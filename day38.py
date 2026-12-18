'''
Encapsultaion --> It is one of the fatries of oop -->It
actually bundles the attributes (data) and mathods (funcations) innto a whole
single unit (class).It is helps to maintain data integrity,
privacy,maintainability,security...it rstricts the direct external accers to
prevent modifications

Types of Attributes:
Public --> can be accessibe anywhere inside and outside the class
protected -->we wanted to make it for internal use.can be accessible outside the class
private --> hidden cannot be accessed directly

For uasge of above attributes we use underscore notation..

#Usage of public attributes

class Users:
    """Public attributes usage"""
    def __init__(self,name):
        self.name = name
    def display(self):
        return f'{self.name} is a student of PFS-VSP-007 batch'
user1 = Users("phaneswar")
print(user1.display())
user2 = Users("vijay")
print(user2.display())
user2.name = "Rikka vijay" #here we are modifying the attribute
print(user2.display())
user1.age = 21 #here age is used in runtime
print(user1.age)
user2.place = "od" #here palce is also used
print(user2.place)
print(user2.place)
print(user1.__dict__)
print(user2.__dict__)


class Users:
    """Public attributes usage"""
    def __init__(self,name):
        self.name = "phaneswar"
    def display(self):
        return f'{self.name} is a student of PFS-VSP-007 batch'
st1 = Users("vijay")
print(st1.display())
print(st1.name)
st2 = Users("kaushik")
print(st2.display())
st2.name = "vijay" #her we are modifying this...
print(st2.display())


#usage of Protected attributes -->we use single leading underscore
#it is just signaled or intended only for internal use within class
#and its subclasses...

class Users:
    """Usage class with protected attributes"""
    def __init__(self,name,_otp):
        self.name = name
        self._otp = _otp
    #Instance Method
    def display(self):
        print(f'{self.name} is in PFS-VSP-007 batch and is lazy sometimes')
        print(f' OTP to get access is {self._otp}')

user1 = Users("Rakesh",654321)
print(user1.name,user1._otp)
user1.display()
#we can also modify the protected attributes
user1._otp = 12365
user1.display()


#Private Attributes --> we use special notations as doubleleading underscore..
#such as __password -->Accessible only inside the class and cannot be
#diretly modified

class CodegnanPortal:
    """Codegnan Portal with users data"""
    def __init__(self,username,_otp,__password):
        self.user = username
        self._otp = _otp
        self.__password = __password
    def display(self):
        print(f'Student Username is {self.user}')
        print(f'Student has received OTP as {self._otp}')
u1 = CodegnanPortal("Phaneswar",12878," fromod222")
#print(u1.user,u1._otp,u1.__password)
print(u1.__dict__)
print(u1._CodegnanPortal_password) #here password can be called using
#NameMangling
u1.display()
'''
#In above case we prefer NameMangling but the rigth way usage of
#Accessors and Modifiers in Python (getter() and setter() methods)

class CodegnanPortal:
    """Codegnan Portal with users data"""
    def __init__(self,username,_otp,__password):
        self.user = username
        self._otp = _otp
        self.__password = __password
    def get_password(self):
        #return "******"
        return self.__password
    #to modify the private attribute we use setter() method
    def set_password(self,new_password):
        if len(new_password) <=6:
            print("Password criteria not matched,enter more than 6 character")
        else:
            self.__password = new_password
            print("Now Password is Updated")
    
u1 = CodegnanPortal("phaneswar",1432,"bow__bow_from_NAD")
print(u1.get_password())
u1.set_password("phane")
print(u1.get_password()) #as it isnot greater than 6 its not allowed
u1.set_password("phaneswar")
print(u1.get_password())
print(u1.__dict__)
