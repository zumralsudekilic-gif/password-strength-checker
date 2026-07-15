print("=======================================")
print("     PYTHON PASSWORD STRENGTH CHECKER")
print("=======================================")

passwords = [
    "zumra",
    "Zumra2004",
    "A@9#K7!Lm2"
]

print("\nPassword List")
print("0 -", passwords[0])
print("1 -", passwords[1])
print("2 -", passwords[2])

print("\nMenu")
print("1 - Check a sample password")
print("2 - Add your own password")

choice = input("Choose an option (1-2): ")

if choice == "2":
    new_password = input("Enter your password: ")
    passwords.append(new_password)
    print("Password added successfuly.")
    print("New index:", len(passwords) - 1)
print("\nCurrent Password List:")
print(passwords)

index = int(input("\nEnter password index: "))

selected = passwords[index]

print("\nSelected Password:", selected)

if len(selected) >= 12 and any(c.isdigit() for c in selected) and any (not c.isalnum() for c in selected):
    print("WHITE - Strong Password")

elif len(selected) >= 8 and any(c.isdigit() for c in selected):
    print("GREY - Medium Password")

else:
    print("BLACK - Weak Password")
