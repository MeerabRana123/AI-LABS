#Q14 — Password Validator

password = input("Enter password: ")

lower = 0
upper = 0
digit = 0
special = 0
special_count = 0

for i in password:
    if i.islower():
        lower = 1
    elif i.isupper():
        upper = 1
    elif i.isdigit():
        digit = 1
    elif i in "$#@":
        special_count += 1
        
        

if len(password) >= 6 and len(password) <= 16:
    if lower == 1 and upper == 1 and digit == 1 and special_count == 2 :
        print("Valid Password")
    # elif len(special_count) <=2:
    #     print("Valid Password")
    else:
        print("Invalid Password")
else:
    print("Invalid Password")