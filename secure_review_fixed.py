# Secure Login System

import getpass

CORRECT_USERNAME = "admin"

username = input("Enter username: ")
password = getpass.getpass("Enter password: ")

if len(password) < 8:
    print("Password must contain at least 8 characters.")
elif username == CORRECT_USERNAME and password == "admin123":
    print("Login Successful!")
else:
    print("Invalid Username or Password")