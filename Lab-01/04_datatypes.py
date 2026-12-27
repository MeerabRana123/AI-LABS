a=1432
print(type(a))
# result <class 'int'>

b=(-4352)
print(type(b))
# result <class 'int'>

c=0
print(type(c))
# result <class 'int'>

d=1.03
print(type(d))
# result <class 'float'>

e=11.23
print(type(e))
# result <class 'float'>

f=.023
print(type(f))
# result <class 'float'>

g=2.12e-10
print(type(g))
# result <class 'float'>

h=5E220
print(type(h))
# result <class 'float'>



#------------------------Complex Numbers-------------------------

x=complex(1,2)
print(type(x))
print(x)
# Result : <class 'complex'>
#(1+2j)

z=1+3j
print(type(z))
# Result <class 'complex'>

#-----------------------Boolean(bool)-----------------------

x=True
print(type(x))
# <class 'bool'>

y=False
print(type(y))
# <class 'bool'>

# Also Keep in mind True and False are case-sensitive and true and false are not-defined !

#---------------------Strings----------------------------
str1="String 1" # string must be written in double quotes
str2='String 2' # string can alse be written in single quotes
print(str1)
print(str2)

# NOTE :If we use sinle quote on one side and double on other or other way around , it will throw a syntax error


#Single quote within double quotes

str2="Day's" 
print(str2)
# Result : Day's

#Double quote within single quotes

str4='Day"s'
print(str4)
# Result : Day"s

#NOTE : We cannot use single quotes within single quotes or double quote within double quotes

#---------------Special Characters-------------------

print("This is backslash Mark(\\)")
# This is backslash Mark(\)

print("This is a tab \t key")
# This is a tab    key

print("These are \'single quotes\'")
# result : These are 'single quotes'

print("These are \'double quotes\'")
# result : These are 'double quotes'

print("This is a new line\nNew line")