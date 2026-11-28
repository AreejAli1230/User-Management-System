
users = []

while True:
    print("\n===== USER MANAGEMENT SYSTEM =====")
    print("1. Add User")
    print("2. View Users")
    print("3. Search User")
    print("4. Delete User")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        email = input("Enter Email: ")

        user = {
            "name": name,
            "age": age,
            "email": email
        }

        users.append(user)
        print("User Added Successfully!")

    elif choice == "2":
        if len(users) == 0:
            print("No Users Found!")
        else:
            for user in users:
                print(user)

    elif choice == "3":
        name = input("Enter Name to Search: ")
        found = False

        for user in users:
            if user["name"].lower() == name.lower():
                print("User Found:", user)
                found = True

        if not found:
            print("User Not Found!")

    elif choice == "4":
        name = input("Enter Name to Delete: ")
        found = False

        for user in users:
            if user["name"].lower() == name.lower():
                users.remove(user)
                print("User Deleted Successfully!")
                found = True
                break

        if not found:
            print("User Not Found!")

    elif choice == "5":
        print("Thank You! Goodbye.")
        break

    else:
        print("Invalid Choice!")
