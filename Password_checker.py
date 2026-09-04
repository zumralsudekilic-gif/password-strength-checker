print("=======================================")
print("     PYTHON PASSWORD STRENGTH CHECKER")
print("=======================================")

passwords = [
    "zumra",
    "Zumra2004",
    "A@9#K7!Lm2",
]

print("\nPassword List")
for index, password in enumerate(passwords):
    print(index, "-", password)

print("\nMenu")
print("1 - Check a sample password")
print("2 - Add your own password")

choice = input("Choose an option (1-2): ").strip()

if choice == "2":
    new_password = input("Enter your password: ")
    passwords.append(new_password)
    print("Password added successfully.")
    print("New index:", len(passwords) - 1)
elif choice != "1":
    print("Invalid menu selection.")
    raise SystemExit

print("\nCurrent Password List:")
for index, password in enumerate(passwords):
    print(index, "-", password)

try:
    index = int(input("\nEnter password index: "))
    selected = passwords[index]
except (ValueError, IndexError):
    print("Please enter a valid password index.")
    raise SystemExit

print("\nSelected Password:", selected)

if (
    len(selected) >= 12
    and any(character.isdigit() for character in selected)
    and any(not character.isalnum() for character in selected)
):
    print("WHITE - Strong Password")
elif len(selected) >= 8 and any(character.isdigit() for character in selected):
    print("GREY - Medium Password")
else:
    print("BLACK - Weak Password")
