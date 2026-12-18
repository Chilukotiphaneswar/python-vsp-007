'''
Inheritance ----> it is one of the key Features Of OOP . IT allows the Properties of
Acqustion from one class to another Class base Class (Parent Class) and Derived class (Child Class)...
Properties (attributes and methods)

Inheritance Promotes ---> CODE Resuability,Maintainbility , Better Organization...

Syntax:
Class Baseclass:
       ............
       statements(s).....
       ............
Class DerivedClass(BaseClass):
      .........
      Statements(s).....


#Scenario of the user name Updating in the portal....

class Users:   #base class
    """User details"""
    def __init__(self,fname,lname):
        self.fname = fname
        self.lname = lname
    def full_name(self):
        return self.fname + self.lname
user1=Users("BALU","BK")
print(user1.full_name())
print(user1.__dict__)

class UpdateUsers(Users):  #Derived class (child class)
    def update_name(self):
        return self.fname.title().strip()+" "+self.lname.title().strip()
    
user2 = UpdateUsers("BALU","GAMER")
print(user2.full_name())
print(dir(user2))
print(user2.update_name())

#Single Inheritance --> It OCCURS WHEN ONE CHID INHERITS
#the properties from one parent class -->Fingerprint


class parent:
    pass
class child(parent):
    pass


#banking scenario

class RBI:
    """Parent class with major cash holding"""
    available_cash = 10000000 #calss attribute
    @classmethod
    def rbi_cash(cls):
        print(f'RBI has {cls.available_cash}')
class SBI(RBI):
    pass
class HDFC(RBI):
    hdfc_cash = 50000000
    @classmethod
    def hd_cash(cls):
        print(f'HDFC cash is {cls.hdfc_cash}')
#sbi_accnt = SBI()
#print(dir(sbi_accnt))
#print(sbi_accnt.available_cash)
#sbi_accnt.rbi_cash()
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()


class RBI:
    """Parent class with major cash holding"""
    cash = 10000000 #calss attribute
    @classmethod
    def rbi_cash(cls):
        print(f'RBI has {cls.cash}')
class SBI(RBI):
    pass
class HDFC(RBI):
    cash = 50000000
    @classmethod
    def hd_cash(cls):
        print(f'HDFC cash is {cls.cash}')
        #print(f'Total cash is {cls.cash + cls.cash}')
        print(f'Total cash is {cls.cash + RBI.cash}')
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()
print(RBI.cash)
print(HDFC.cash)


#now let us implement the same using Constructor
#Kid --> Father Scenario

class Father:
    """Father class will have some property value"""
    def __init__(self):
        self.property = 5000000
    def father_property(self):
        print(f'Father property is {self.property}')
class Kid(Father):
    pass
k = Kid()
print(k.property)
k.father_property()



#now we extend same example

class Father:
    """Father class will have some property value"""
    def __init__(self):
        self.property = 5000000
    def father_property(self):
        print(f'Father property is {self.property}')
class Kid(Father):
    def __init__(self):
        self.property = 100000
    def Kid_property(self):
        print(f'Kid own property is {self.property}')
        print(f'Kid Final property is {self.property + self.property}')
k = Kid()
k.Kid_property()
k.father_property() #Constructor overriding is happening

In above case Parent class constructtor is overriden so now we have the usage of super()
--> Constructor Overriding
--> super().__init__() --> calls superclass constructor with args
--> super().__init__(args) -->calls superclass constructor with args
-->super().method()--> calls superclass method..
'''
class Father:
    """Father class will have some property value"""
    def __init__(self):
        self.property1 = 5000000
    def father_property(self):
        print(f'Father property is {self.property}')
class Kid(Father):
    def __init__(self):
        super().__init__()
        self.property = 100000
    def Kid_property(self):
        print(f'Kid own property is {self.property}')
        print(f'Kid Final property is {self.property +self.property1}')
k = Kid()
k.Kid_property()
k.father_property()




