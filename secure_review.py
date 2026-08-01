# Simple Login System

username = input("Enter username: ")
password = input("Enter password: ")

# Hardcoded credentials (Security Issue)
if username == "admin" and password == "admin123":
    print("Login Successful!")
else:
    print("Invalid Username or Password")