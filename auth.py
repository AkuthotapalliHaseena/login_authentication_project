from users import users
from secured_page import secured_page
def register():
    print("\n--- Register ---")
    username = input("Enter username: ")
    
    if username in users:
        print("Username already exists! Try again.")
    else:
        password = input("Enter password: ")

        if (len(password) > 6 and
            any(c.isupper() for c in password) and
            any(c.islower() for c in password) and
            any(not c.isalnum() for c in password)):

            users[username] = password
            print("Registration successful!")

        else:
            print("Password must:")
            print("• Be more than 6 characters")
            print("• Contain uppercase, lowercase and special character")

def login():
    print("\n--- Login ---")
    username = input("Enter username: ")
    password = input("Enter password:")
    
    if username in users and users[username] == password:
        print("Login successful!")
        secured_page(username)
    else:
        print("Invalid username or password!")