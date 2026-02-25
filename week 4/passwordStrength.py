password = input("Password : ")
symbols = "!@#$%^&*"
bad_list = ["password", "admin", "welcome", "12345678"]

has_upper = False
has_lower = False
has_digit = False
has_special = False
flags = 0

for i in password :
    if i.isupper():
        has_upper = True
    if i.islower():
        has_lower = True
    if i.isdigit():
        has_digit = True
    if i in symbols:
        has_special = True

if has_upper == True:
    flags += 1
if has_lower == True:
    flags += 1
if has_digit == True:
    flags += 1
if has_special == True:
    flags += 1

#Final checks
if flags == 4 and len(password) > 12:
    print("Very strong password")
if flags == 3 and len(password) > 8:
    print("Good password")
if flags == 2 or len(password) < 8:
    print("Weak password")
if password in bad_list:
    print("Weakest")

