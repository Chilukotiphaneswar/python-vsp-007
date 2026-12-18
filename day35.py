'''
'''
import re

#res.sub()--> it will substitute the given matched pattern
#replaces the matched text --> replaces all that occurances
'''
text = "I love cat and the cat is in the room,the cat is sleeping."
result = re.sub(r"cat","dog",text)
print(result)
g = re.sub(r"\s","$",text)
print(g)
text = "Python 45days Codegnan9 years"
j = re.sub(r'\d',"**",text)
print(j)
o = re.sub(r'\w',"**",text)
print(o)
k = re.sub(r'\D',"**",text)
print(k)
h = re.sub(r'\W',"**",text)
print(h) 


#re.fullmatch() -->checks whether the entire string matches the given patterns
#-->mainly used in date validations such a Email validation,Moblie Number,
#Pan validations,Aadhar validation

result = re.fullmatch(r'\d{10}', "9873452156")
print(result)
print(result.group())
#mobile Number validations -->must start witj 6,7,8or9
#must contain only 10 digits
mobile = input("enter the mobile number:")
if re.fullmatch(r"^[6-9]\d{9}$",mobile):
    print("valid mobile number")
    with open("date.txt","w")as f:
        f.write(mobile)
else:
    print("Invalid moblie number")
'''
#Email ID validation -->
#^ --> beginning of the string
#^[A-Za-Z0-9._%+-]+-->Username
#@ -->Mandatory symbol
#[A-Za-z0-9.-]+ Domain names
#\. -->Dot
#[A-Za-z]{2,} --> Domai name extensions (.com,.in,.org etc.,)
#$ -->end of String
'''
email = input("enter the email:")
if re.fullmatch(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$",email):
    print("valid Email")
else:
    print("Invalid email")


#re.split(),re.compile()
#re.split() -->splits a string wherever the given pattern matches

text = "apple,banana;orange,grapes:kiwi"
result = re.split(r"[,:;]",text)
print(result)
'''
#re.compile() -->when the same pattern is used many times in a program

text = "Python 30 Aptitude 20 SQL 20 Softskills 15 Problem Solving 15"
pattern = re.compile(r"[A-Za-z]+")
print(pattern)
for i in pattern.findall(text):
    print(i)
for i in pattern.finditer(text):
    print(i.group(),i.start(),i.end())

#TASKS:
#PAN validations -->validate the input as PAN number
#Aadhar validation --> must contain 12 digits
#USERname validation --> only alphabets,digits,underscore,no spaces,no symbols

import re
pan = input("Enter the PAN Number: ")
name = input("Enter the Surname / Entity Name: ")
if re.fullmatch(r"[A-Z]{3}[PCHFATBLJG][A-Z][0-9]{4}[A-Z]", pan):
    if pan[4] == name[0].upper():
        print("Valid PAN Format")
        with open("data.txt", "w") as f:
            f.write(pan)
    else:
        print("Invalid PAN: 5th character does not match the name")
else:
    print("Invalid PAN Format")


import re
aadhar = input("Enter the Aadhaar Number: ")
if re.fullmatch(r"[2-9]\d{11}", aadhar):
    print("Valid Aadhaar format")
else:
    print("Invalid Aadhaar format")
