print("================================")
print("     ALEX AI PROJECT ASSISTANT")
print("================================")

name = input("What is your name? ")

print()
print("Welcome,", name)
print()
print("What would you like to create?")
print()
print("1. AI Video")
print("2. AI Image")
print("3. AI Application")
print("4. Exit")
print()

choice = input("Enter your choice: ")

print()

if choice == "1":
    print("You selected AI Video.")
elif choice == "2":
    print("You selected AI Image.")
elif choice == "3":
    print("You selected AI Application.")
elif choice == "4":
    print("Goodbye,", name)
else:
    print("That is not a valid option.")