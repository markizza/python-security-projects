password = input("Enter a password: ")

if len(password) < 8:
    print("Password is too short")
elif password.isalpha():
    print("Add numbers for better security")
elif password.isdigit():
    print("Add letters for better security")
else:
    print("Strong password")