'''
Built-in modules --> math,os,sys,platform,random,time,datetime...

#pip install <module>
import math #it has all math constants,trigonmetric and basic math fucntions
#print(help(math))#we can use help(obj) to get complete reference
print(math.ceil(2.1)) #returns the next higher value -->int
print(math.floor(2.9))#returns the lowest value of given value--> int
print(math.e)#returns exponential value
print(math.exp(2))
print(math.log(2))
print(math.log10(2))
print(math.pi)
print(math.factorial(54))
print(math.pow(3,5)) #returns x**y
print(math.sqrt(6))
print(math.trunc(5.5))
print(math.modf(5.43)) #returnsreal and integral part

'''
#os module ---> os module provides functions to interact with the operating
#system
import os
#current directory
'''
print(os.getcwd()) #returns current working directory
print(os.listdir()) #returns the list of all files and folders in cwd...
for i in os.listdir():
    print(i)

#we can also create a folder and remove a folder
#print(os.mkdir("phaneswar"))
#print(os.removedirs("C:/Users/phane/OneDrive/Desktop/python/phaneswar"))
print(os.path.exists("phaneswar"))


#sys ----> System specific parameters and functions
import sys
print(f'Python Version: {sys.version}')
print(sys.path)



#platform -->system and platform information
import platform
print(platform.system())
print(platform.release())
print(platform.processor())

'''
#random -->generating random numbers and choice
import random,time
#print(random.random()) #returns a value in interval of [0,1)
#to generate random integers
#print(random.randint(1,10)) #returns random integer in [a,b]
#OTP generation
'''
for i in range(10):
    print(random.randint(1000,9999))
    time.sleep(3) #we can keep number of seconda as input
#lets get a word
'''
user = input("enter any-->Rock,Paper,Scissors").lower()
print(user)
system = random.choice(["rock","paper","scissors"])
print(system)

#Tack -->finish the rock paper scissors game
when = ["last year","long back","onceupon a time"]
who = ["devara","rocky Bhai"]
print(f"here comes the story of {random.choice(who)} and is of \{random.choice(when)}")

#task -->build a story generator....
