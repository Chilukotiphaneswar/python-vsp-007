'''
Regular Expressions---> A Regular Expression (RegEx) is a sequence of characters
that defines a search pattern. It is used to search, find, match, extract, validate and
replace text efficiency..

Python provides a built-in-module-in module--> re --> Web Development,
Data Validation, Data Cleaning and Text Processing
'''
#\W -->ArithmeticError Any word character (letters,underscore,digits) -->[a-zA-Z0-9]
#\d -->Any digit [0-9]
#\w--> Any non word character (spaces,symbols) --> [^a-zA-Z0-9]
#\D -->Any non digit -->[^0-9]
#\s -->any whitespace characters -->[\t\n\r]
import re
'''
text = "Order Id: 4325"
result = re.search(r'\d+',text)
#result = re.search(r'\w+',text)
print(result)
print(result.start()) #returns the inbox of the st
print(result.group()) #returns the grouped object
print(result.end()) #returns the index of end of the substring

a = "\n"
print(a)
print(len(a))
b = r"\n"  #A new string tells python to treat backslashes (\) also as a char
print(b)
print(len(b)) 

'''

#regular expreesion funcations -->re.match(),re.search(),re.findall()
#re.fullmatch(),re.sub(),re.split()...


#re.match() -->checks whether the pattern matches only at the beggining
#of the string..if the beggining matches -->it returns a match objects
'''
result = "Hello world"
g = re.match(r"Hello",result)
print(g)
if g:
    print("Match is found")
else:
    print("NO Match")
'''

#re.search() -->searches the entire string and returns only the first
#occurance of the pattern

text = "Codegnan is of 9 years old"
result = re.search(r"\d+",text)
#print(result)
#print(result.group())
#re.findall() -->returns all matching patterns as a list
h = re.findall(r'\d+',text)
#print(h)
#print(*h)

subjects = "Python 3 java 21 C++ 23 HTML 5 CSS 3"
#stack = re.findall(r'\w+',subjects)
stack = re.findall(r'[A-Za-z]+',subjects)
print(stack)
versions = re.findall(r'[0-9]+',subjects)
print(versions)

#re.finditer(),re.sub(),re.compile(),re.split()

#re.finditer()--> returns an iterator of match objects.each match objects
#contains info such as -->matched text,starting index,ending index

#we will use it when we need both matched value and its position

text = "Python 45 Aptitude 60 FastAPI 45"
result = re.finditer(r"[A-Za-z]+",text)
print(result)
#print(*result)
for i in result:
    print(i.group(),i.start(),i.end())

#YOU have text as below get only special characters from it
text = "Python@123#"
h = re.findall(r"\w+",text)
print(h)
k = re.findall(r"^\w+",text)
print(k)
l = re.findall(r"\w+",text)
print(l)
