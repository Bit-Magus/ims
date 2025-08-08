from user_manager import UserManager

def main():
    user_manager = UserManager()
    print("WELCOME TO THE DIGITAL STORE")
    while True:
        print("\n1. Create Account")
        print("2. Login")
        print("3. Admin Login")
        print("4. Update Details")
        print("5. Delete My Account")
        print("6. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            user_manager.create_account()
        elif choice == "2":
            user_manager.login()
        elif choice == "3":
            user_manager.admin_login()
        elif choice == "4":
            user_manager.update_details()
        elif choice == "5":
            user_manager.delete_account()
        elif choice == "6":
            print("Exiting the program. Thank you!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
