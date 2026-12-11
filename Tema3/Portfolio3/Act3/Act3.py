email = input("Enter your email address: ")

if email.count("@") == 1:
    parts = email.split("@")

    print(parts[0] + " | " + parts[1])
else:
    print("Invalid email address.")