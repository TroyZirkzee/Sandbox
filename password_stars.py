"""
password_stars.py
"""

MIN_LENGTH = 5

password = input("Password: ")
while len(password) < MIN_LENGTH:
    print(f"Password must be at least {MIN_LENGTH}")
    password = input("Password: ")
print("*" * len(password))
