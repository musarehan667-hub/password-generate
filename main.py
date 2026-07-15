# LIBRARIES
import random
import string

# PASSWORD STORING VARIABLE
password = ""

# ALPHABETS AND DIGITS
s = string.ascii_letters + string.digits 

# COMPUTER ASK USER THE LENGTH OF PASSWORD
user  = int(input("Enter length of password: "))

# IF LENGTH HIGHER THAN 10 PASSWORD IS NOT GENERATED
if user > 10:
    print("length is too higher.")

# IF LENGTH LOWER THAN 10 PASSWORD IS GENERATED
else:
    for i in range(user):
        password += random.choice(s)
    print("YOUR PASSWORD IS:" ,password)
