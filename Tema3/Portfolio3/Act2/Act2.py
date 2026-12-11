full_name = input("Enter your full name: ")
errors = []

parts = full_name.strip().split()

if len(parts) < 2:
    errors.append("You must enter at least your name and first surname")

if any(c.isdigit() for c in full_name):
    errors.append("Full name cannot contain numbers")

if errors:
    print("Errors:")
    for error in errors:
        print(f" - {error}")
else:
    raw_username = (parts[0][0] + parts[1]).lower()
    
    username = (raw_username
                .replace("á", "a")
                .replace("é", "e")
                .replace("í", "i")
                .replace("ó", "o")
                .replace("ú", "u"))
    
    print(f"Generated username: {username}")