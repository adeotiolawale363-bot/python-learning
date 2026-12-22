# this is a comment
print('path:c\\user\\olawale\n\n\n')
 #print('hi python')
print ('-------------------\n')
print('[ LEARN \t\b PYTHON   ]')
print('--------------------')
print("your learning path:\n\t- python basics\n\t- data engineering\n\t- AI")
X=1
print(X)
X=2         

print(X+3)
print("info@datawithbaraa.com")
print("support@datawithbaraa.com")
print("www.datawithbaraa.com") 
 # data types
a=10 # integer
b=3.15 # float
c="Hello" # string
d=True # boolean
e= [1,2,3,4,5] # list
f= (1,2,3,4,5) # tuple
h=None # NoneType
i=" " # string blank
j={"key1": "value1", "key2": "value2"} # dictionary
text= "hi"
number= 10
print (text.upper())
print(number.bit_length())
# challemge
age =22
height: 5.9


print(type(text))
print (number.bit_length())
name = "adeoti olawale "
print (type(name))

age =22
print (type(age))
# math 
password= "123a"
print(len(password))

if len(password) < 8:
    print("your password is to short!")
# math
text= """
Python is easy to learn.
Python is powerful. 
many people love python programming language. # case sensitive
"""
print(text.count("Python"))
 # transformation
price="12345,987"
print(price.replace(",","."))
DOB= "22-6-2004"
print (DOB .replace("-", "/"))
phone= "+49 (176) 123-4567"
print(phone.replace("+","00").replace("(","").replace(")","").replace("-","").replace(" ",""))
 # Transformation
first_name= "adeoti"
last_name= "olawale"  
last_name= first_name + " - " + last_name
print (last_name)
# transformation file path
file_path= "c:\\user\\olawale\\datawithbaraa\\python\\hello.py"
print(file_path)
# or
folder_path=  "c:\\user\\olawale\\" 
file_path = "datawithbaraa\\python\\hello.py"
full_path= folder_path + file_path
print(full_path)
# f-string
name = "adeoti"
age = 22
is_student = True
print (f"my name is {name}, I am {age} years old, and student status is {is_student}.")
print(f"2+3={2+3}")
# split transformation
date = "2026-12-03 11:48"
print(date.split(" "))

csv_file ="1234,independence,nigeria,i960-10-01"
print(csv_file.split(","))
 # string  reptition transfomatiom
print("ha" * 3)

print ("#"  * 30)
print ("#" * 30)
# extracting data . indexes & slicing
text =" python"

#extracting first character
print(text[0])
print(text[-6])
date= "2026-12-10"
# extract the year 
print(date[0:4])

# extract the month
print(date [5:7])

# extract the day
print(date[8:10])

#white space cleaning
text = "  python  " .strip()
print(text)

text= " python programming language" .lstrip()
print (text)

text  ="engineering  ".  rstrip()
print(text)

text= "####absd##".strip("#")
print(text)

# case cleaning
text = "python PROGRAMMING"
print(text.lower())
print(text.upper())
text = "968-olawale, (data engineer) ;; 22years old"
name, details = text.split("968-", 1)
role, age = details.split(" ;; ", 1)
name = name.lower()
role = role.strip("() ")
age = age.lower().replace("years old", "").strip()
print(name)
print(role)
print(age)

#string function search
phone = "+49 (176) 123-4567"
print(phone.startswith("+49"))

phone= "+234-7064-4744754"
print(phone.startswith("+234"))

phone= "+46 (176) 123-4567"
print(phone.startswith("+47"))

email="afitkaduna@gmail.com"
print( email.endswith("@gmail.com"))
print (email.endswith("@yahoo.com"))

# find
phone1 = "+49 (176) 123-4567"
print(phone1[phone1.find("-")+1:])

#validation
country= "nigeria"
print(country.isalpha())

phone= "23470644744754"
print(phone.isnumeric())

 # number functions
x=5
y=5.7
z =2+3j
print(type (x))
print(type(y))
print(type(z))
print (float(y))
 # operators
print(5+3)
print(5-3)
print(5*3)
print(5/3)
print(5//3)
print(5%3)
print(5**3)
 #mesure distance
print(abs(5-7))
import math
from random import random
from unittest import case
 #rounding numbers
price=68.0772150000
print(round(price))
print(round(price, 2))
print (math.floor(price))
print(math.ceil(price))
print(math.trunc(price))
print(int(price))
#function random
import random
print(random.random())
print(random.randint(1,100)) 

 # validation
x=7.1
print(x.is_integer())

y=76.0
print (y.is_integer())
print(isinstance(x, float))
#challenge
print (random.randint(1,100))

def even(n):
    return n % 2 == 0

random_number = random.randint(1, 100)
print(f"{random_number} is even: {even(random_number)}")

 #logic operators
print(True and False)
print(True)
print(False)
print(type(True))

email= "adeotiolawale@gmail.com"
phone = "07064744754"
username = "Olawale06" 

#Allow regrstraton 
# #Only  if any field is filled
print (any([email,phone, username])) 

 # allow regristration 
 #only  if all field is filled
print (all([email,phone, username]))

# comparison operator
print (10==10)
print ( 7<3)
print (3-2!=1)
print( "a"== "a")
print ("a"== "A")
 # logical operators
print( 3<5 and 5<1)
print (3<4 and 5<6)

print(3<4 or 5<1 )
print (3>1 or 5>4)
# check if system is under pressure
cpu_usage =70
memory_usage=50
print(cpu_usage > 90 or memory_usage >90 )

print (not 3<2)

 # control mixed condition ; using parathensis to control order;

 # allow acess only if the user is logged in 
 # or they are guest
 # but they must not be banned

is_logged_in=True
is_guest= False
is_banned=True

print((is_logged_in or is_guest) and not is_banned)
# membership in()
print("olawale" in["bayo", "shayo", "adewale"] )
domain= "spam.com"
banned_domains=["spam.com", "fake.org","bot.net"]
print(domain not in banned_domains)

# identity operators
x=[a,b,c]
y =[a,b,c]
print (x==y)
print (x is y)
#challenge 
username="olawale"
age =22
print(username, age >=18) 

# conditional statement ; if statement, elif, nested if .etc
score=50
submitted_project= True
if score>=90 and submitted_project:
    print("A+")
elif score >=90:
    print("A")
    
if score >=90:
    print ("P")
elif score >= 80:
        print ("B")
elif score >=70:
     print("C")
#else statement
else:
    print ("F")

# independent if
score = 50
submitted_project = False
if score >=90 :
     print ("high score")
else:
    print ("low score")

if submitted_project:
    print("project is submitted")
else:
     print("project is not submitted")

     # inline if statement
     grade = "high score" if score >= 90 else "low score"
     print(grade)

     #case match
country = "Ghana"  
if country == "United states" :
     print ("US") 
elif country == "India":
     print ("IN")
elif  country== "Germany":
     print ("DE")
elif country== "Nigeria" :
     print ("NIG")
else :
     print( "Unknown Country")

match country:
     case "united states" | "USA" :
         print ("US")
     case "India" :
          print ("IN")
     case  "Egypt" :
          print ("EG")
     case  "Germany" :
          print ("DE")
     case  "Nigeria" :
          print ("NIG")
     case  _:
          print ("Unknown Country")

# challenge
email= "olawale@gmail.com"
# clean the string
email= email.strip()
# email must not be empty
if email== "":
     print ( "email cannot be empty")
# email must contain a '.' and '@'  ` ,m`
elif not('.' in email and '@' in email):
     print ("email must contain . and @")
# email must contain only one '@' symbol
elif email.count( '@')  !=1 :
     print (" email must contain only one @.")
# email must end with '.com', '.org', or '.net'
elif not email.endswith(('.com', '.org', '.net')):
     print ("email must end with .com,.org,.net")
# email must not be longer than 254 characters
elif len(email) > 254:
     print ("email must not be longer than 254 characters")
# email must start and end with letters or digits
elif not (email[0].isalnum() and email[-1].isalnum()):
     print ("email must start and end with letters or digits")
else:
     print ("email is valid")
     
#loops
items="apple" 
for item in items:
    print(f" {item}")

    for number in range (5):
        print(f"round{number}")
for number in range (1,6):
    print(f"round{number}")
for number in range (1,11,2):
    print(f"round{number}")
# for use case real life application
score = [90, 80, 70, 60, 50]
total=0
for score in score:
     total += score
     print ("current total:", total)
print ("final total:", total) 

files=["research.csv", "data.csv", "data.json", "data.xml" ]
for file in files:
   file= file.strip().lower()
print(f"processsing {file}")