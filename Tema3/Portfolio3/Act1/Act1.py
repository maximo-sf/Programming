pwd = input("Enter your password: ")
errors = []

if len(pwd) < 8:
    errors.append("Password must be at least 8 characters long")

if not any(c.isupper() for c in pwd):
    errors.append("Password must contain at least one uppercase letter")

if not any(c.islower() for c in pwd):
    errors.append("Password must contain at least one lowercase letter")

if not any(c.isdigit() for c in pwd):
    errors.append("Password must contain at least one digit")

if errors:
    print("Password errors:")
    for error in errors:
        print(f" - {error}")
else:
    print("Password is valid!")