users = [{"username": "moe", "password": "Moe12345"},
    {"username": "john", "password": "John12345"},
    {"username": "alice", "password": "Alice12345"}]
transactions = []
budgets = []
current_user = None

def register_user():
    """Register new user."""
    print("USER REGISTRATION")
    
    username = input("Enter a username: ").strip()

    while (
        username == "" or any(user["username"].casefold() == username.casefold() for user in users)):
        if username == "":
            print("Username cannot be empty!")
        else:
            print("Username already exists. Please try again!")

        username = input("Enter a username: ").strip()

    # Ask for password
    password = ask_password()

    # Create a dictionary for the new user
    new_user = {"username": username,
                "password": password
                }
    
    # Add the dictinoary to the users list
    users.append(new_user)
    print("\nRegistration successful!")

def ask_password():
    """Create a new password."""
    password = input("Enter password: ")
    while password == "" or len(password) < 8:
        print("Minimum 8 characters")
        password = input("Enter password: ")

    confirm_password = input("Confirm password: ")

    while password != confirm_password:
        print("Password do not match. Please try again!")
        confirm_password = input("Confirm password: ")
    return password
        

def login_user():
    """Allow users to login."""
    print("USER LOGIN")
    login_username = input("Enter username: ").strip()
    login_password = input("Enter password: ")

    for user in users:
        if (user["username"].casefold() == login_username.casefold() and user["password"] == login_password): 
            print("Login Successful!")
            print("Welcome back,", user["username"])
            return True
    print("Invalid username or password!")
    return False

def add_income():
    """Add user income."""
    print("ADD INCOME")
    income_amount = float(input("Enter your income: "))
    
    while True:
        income_amount = input("Enter your income: ")

        try:
            income_amount = float(income_amount)

            if income_amount <= 0:
                print("Amout must be greater than zero!")
            elif income_amount == float("inf") or income_amount == float("-inf") or income_amount != income_amount:
                print("Enter a finite number!")
            else:
                print("Valid income amount!")
                break
        except ValueError:
            print("Invalid input! Please enter numbers only.")

    print("Income has been added.")
    
    
def add_description():
    """Add description"""
    description = input("Enter a description: ").strip()
    if description == "":
        description = "No description"



def display_welcome_menu():
    """Display welcome menu."""
    print("PERSONAL FINANCE MANAGER")
    print("1. Register")
    print("2. Login")
    print("3. Exit")


def display_main_menu():
    """Display the main menu."""
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Edit Transaction")
    print("5. Delete Transaction")
    print("6. View Current Balance")


def main_dashboard():
    """Handle the main choosing."""
    while True:
        display_main_menu()
        choice = input("Enter your choice (1-10): ").strip()

        if choice == "10":
            print("\nLogging out...")
            break

        elif choice in [str(i) for i in range(1,10)]:
            if choice == "1":
                add_income()

        else:
            print("\nInvalid choice. Please try again.")


def main():
    """The main program"""
    while True:
        display_welcome_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            register_user()

        elif choice == "2":
            if login_user():
                main_dashboard()
        
        elif choice == "3":
            print("\nThank you for using Personal Finance Manager!")
            break

        else:
            print("\nInvalid choice. Please try again.")

if __name__ == "__main__":
    main()
