'''
Time,Datetime modules along with re module...
'''
#time module --> It helps to get the basic time functionalities like
#execution time and along with the current time and so on...

import time
#print(dir(time)) #returns the list of all available methods
print(time.time()) #seconds since epoch time 1st jan 1970
#Task : execution time
'''
start = time.time()
for i in range(1000):
    print(i**2)
end = time.time()
print(f'time taken for execution is {(end-start)*1000} milliseconds')

#current time -->ctime()
#print(time.ctime())
#print(time.localtime())
result = time.localtime()
print(result)
d = result.tm_mday #day of the month
m = result.tm_mon
y = result.tm_year
print(f'today is {d}--{m}--{y}')

'''
#datetime modules --->date and time functionalities,string formatting

import datetime
print(dir(datetime))

#working with dates -->datetime module -->datetime class
from datetime import date
t = date.today()
print(t)
print(f"Today's date is {t}")

#Creating a specific date

desired = date(2004,7,23)
print(f'Specific date is : {desired}')

#extract year,month,day
#print("year is",t.year)
#print("month is",t.month)
#print("day is:",desired.day)

#FIND the day of week
print("weekday (0-monday,6-sunday):",t.weekday())
print("weekday (0-monday,6-sunday):",desired.weekday())
print("iso weekday (1-monday,7-sunday):",t.isoweekday())


#working with time -->datetime--> time
from datetime import time
#create a specific time
sp_time = time(17,20,35)
print(f'specific time :',sp_time)
#extracting hours,minutes
print("hour:",sp_time.hour)
print("minute:",sp_time.minute)
#print(time.tzname("IST"))

#we can work with both date and time classes from datetime module
from datetime import datetime
now = datetime.now()
print("current date and time is:",now)

#formatting date and time -->strftime(),strptime()
#%y -->full year,%n(month (01-12) ,%d-->day(01-31)
#%A-->full wekdayname %b--.full mnth name)
#strftime() -->string format of time
f_date= now.strftime("%Y-%m-%d")
print(f_date)
weekdayname = now.strftime("today is %A and we are in %B")
print(weekdayname)

#strptime()-->ArithmeticError stringpoint of time as string -->dateformat
date_string = "08-03-2026"
parsed_date = datetime.strptime(date_string,"%d-%m-%Y")
print("parsed date is",parsed_date)


#timedelta
from datetime import timedelta
#adding 7 days
f_date = now + timedelta(days=7)
print(f_date)
p_date = now - timedelta(days=7,hours=2)
print(p_date)
