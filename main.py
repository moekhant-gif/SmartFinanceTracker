users = []
transactions = []
budgets = []
current_user = None

def register_user():
    print("USER REGISTRATION")
    
    username = input("Enter a username: ").strip()

    while username in users or username == "":
        if username in users:
            print("Username is already existed. Please Try Again!") 
        else:
            print("Username cannot be empty!")

        username = input("Enter a username: ").strip()

    users.append(username)
    print(users)

def display_welcome_menu():
    print("PERSONAL FINANCE MANAGER")
    print("1. Register")
    print("2. Login")
    print("3. Exit")


def display_main_menu():

    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Edit Transaction")
    print("5. Delete Transaction")
    print("6. View Current Balance")


def main_dashboard():
    while True:
        display_main_menu()
        choice = int(input("Enter your choice (1-10): ")).strip

        if choice == "10":
            print("\nLogging out...")
            break

        elif choice in [str(i) for i in range(1,10)]:
            print("\n This feature will be implemented soon.")

        else:
            print("\nInvalid choice. Please try again.")


def main():
    while True:
        display_welcome_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            register_user()

        elif choice == "2":
            print("\nLogin feature coming soon")

            # Temporary access for testing the menu
            main_dashboard()
        
        elif choice == "3":
            print("\nThank you for using Personal Finance Manager!")
            break

        else:
            print("\nInvalid choice. Please try again.")

if __name__ == "__main__":
    main()
