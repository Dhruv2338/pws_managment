# import random
# import string

# password = {}
# try:
#     with open("password.txt", "r") as file:
#         for line in file:
#             key, value = line.strip().split(":")
#             password[key] = value
# except FileNotFoundError:
#     print("Password file not found. A new one will be created.")


# def generate_pwd(length=8):
#     characters = string.ascii_letters + string.digits + string.punctuation
#     return ''.join(random.choice(characters) for _ in range(length))


# while True:
#     print("-----Password Management System-----")
#     print("1. Generate Password")
#     print("2. View Passwords")
#     print("3. Update Password")
#     print("4. Delete Password")
#     print("5. Exit")

#     choice = input("Enter your choice (1-5): ")

#     if choice == '1':
#         site = input("Enter site name: ")
#         pwd = input("Enter password: ")
#         password[site] = pwd
#         with open("password.txt", "a") as file:
#             file.write(f"{site}:{pwd}\n")
#         print(f"Password for {site} added successfully!")
#     elif choice == '2':
#         if not password:
#             print("No passwords found.")
#         else:
#             print("-----Password List-----")
#             for site, pwd in password.items():
#                 print(f"Site: {site}, Password: {pwd}")
#     elif choice == '3':
#         print("generate password", "update password")

#     elif choice == '4':
#         site = input("Enter site name to delete: ")
#         if site in password:
#             del password[site]
#             with open("password.txt", "w") as file:
#                 for key, value in password.items():
#                     file.write(f"{key}:{value}\n")
#             print(f"Password for {site} deleted successfully!")
#         else:
#             print(f"Password for {site} not found.")

#     elif choice == '5':
#         break













import random
import string

password = {}

# Load passwords
try:
    with open("password.txt", "r") as file:
        for line in file:
            key, value = line.strip().split(":", 1)
            password[key] = value
except FileNotFoundError:
    pass

# Generate password
def generate_pwd(length=8):
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

# Save passwords
def save():
    with open("password.txt", "w") as file:
        for site, pwd in password.items():
            file.write(f"{site}:{pwd}\n")

# Main menu
while True:
    print("\n--- Password Management System ---")
    print("1. Generate Password")
    print("2. View Passwords")
    print("3. Update Password")
    print("4. Delete Password")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        site = input("Enter site name: ")
        pwd = generate_pwd()
        password[site] = pwd
        save()
        print("Generated Password:", pwd)

    elif choice == '2':
        for site, pwd in password.items():
            print(site, ":", pwd)
        if not password:
            print("No passwords found.")

    elif choice == '3':
        site = input("Enter site name: ")
        if site in password:
            password[site] = input("Enter new password: ")
            save()
            print("Password updated!")
        else:
            print("Site not found.")

    elif choice == '4':
        site = input("Enter site name: ")
        if site in password:
            del password[site]
            save()
            print("Password deleted!")
        else:
            print("Site not found.")

    elif choice == '5':
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
