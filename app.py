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

    project_title = input("What is your project title? ")
    video_style = input("What video style do you want? ")
    duration = input("How long should the video be? ")

    print()
    print("Project details saved:")
    print("Title:", project_title)
    print("Style:", video_style)
    print("Duration:", duration)
    
elif choice == "2":
    print("You selected AI Image.")
elif choice == "3":
    print("You selected AI Application.")
elif choice == "4":
    print("Goodbye,", name)
else:
    print("That is not a valid option.")
