from auth import register, login

def main():

    while True:
        print("\n===== Login Authentication System =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            login()

        elif choice == "3":
            print("Thank you! Exiting...")
            break

        else:
            print("Invalid choice! Try again.")

main()