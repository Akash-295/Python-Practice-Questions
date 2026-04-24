def is_valid_password(password):
    if len(password)<8:
        return False

    has_upper = False
    has_lower = False
    has_digit = False
    has_spacial = False

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in "!@#$%^&*()-_+=":
            has_spacial = True
            
    return has_upper and has_lower and has_digit and has_spacial

password = input("Enter your password: ")

if is_valid_password(password):
    print("Valid password.")
else:
    print("invalid password.")
    print("Password must be at least 8 characters.")
    print("Password must contain at least one uppercase letter.")
    print("Password must contain at least one lowercase letter.")
    print("password must have one digit.")
    print("password must have at least one spacial character.")