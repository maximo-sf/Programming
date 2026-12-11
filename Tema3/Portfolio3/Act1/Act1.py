# act01a_password.py
pwd = input("Password: ")
errors = []

if len(pwd) < 8:
    errors.append("at least 8 characters")

has_upper = False
has_lower = False
has_digit = False

for l in pwd:
    if l.isupper():
        has_upper = True
    elif l.islower():
        has_lower = True
    elif l.isdigit():
        has_digit = True

if not has_upper:
    errors.append("not upper")
if not has_lower:
    errors.append("not lower ase letter")
if not has_digit:
    errors.append("not digit")

if len(errors) == 0:
    print("Valid password")
else:
    print("Invalid password. It needs:")
    for e in errors:
        print("-", e)