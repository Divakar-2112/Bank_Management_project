# Bank Account Management System
class Bank:
    
    username = []

    def __init__(self, user_id, name, password, email, balance=0):
        self.user_id = user_id
        self.name = name
        self.password = password
        self.email = email
        self.balance = balance
        self.transaction_history = []

    # Method to view user details
    def view_user(self):
        return f"Id:{self.user_id},Name:{self.name},Password:{self.password},Email:{self.email}"
    
    @staticmethod
    def account_create(user_objects):
        import re
        name = str(input("Enter a name: ")).upper()
        password = input("Enter a password: ")
        email = input("Enter a email:").lower()
        valid_mail = r"^[a-zA-Z0-9]+@gmail\.com$"
        valid_pass = r"^[a-zA-Z0-9]{8,}$"
        # Validate email and password
        if not re.match(valid_mail, email):
            print("⚠️ Invalid Email. Only Gmail accounts are allowed.")
            
        elif not re.match(valid_pass, password):
            print("⚠️ Password must be atleast 8 chars, with upper, lower & digit.")
        else:
            # Check if email already exists
            for user in user_objects:
                if user.email == email:
                    print("⚠️ Email already exists. Please try with different email.")
                    break
            else:
                balance = 0
                user_id = max((user.user_id for user in user_objects),default=0) + 1
                new_account = Account(user_id, name, password, email, balance)
                user_objects.append(new_account)
                print(f"✅ user name {name} created sucessfully.")
                return new_account


# Account class inheriting from Bank
class Account(Bank):

    # Method to check balance
    def check_balance(self):
        print(f"💰 Your Current Balance is :₹ {self.balance}")

    # Method to deposit amount
    def deposit_amount(self, amount):
        if amount <= 0:
            print("❌ Amount must be positive")
            return
        self.balance += amount
        self.transaction_history.append(f"Deposited ₹{amount} 💵")
        print(f"✅ ₹ {amount} Deposited Sucessfully. 💵")

    # Method to withdraw amount
    def withdraw_amount(self, amount):
        if amount <= 0:
            print("❌ Amount must be positive.")
            return
        if self.balance >= amount:
            self.balance -= amount
            self.transaction_history.append(f"Withdraw ₹{amount} 💸")
            print(f"✅ ₹{amount} withdraw successfully. 💸")
        else:
            print("⚠️ Insufficient balance.")

    # Method to transfer money to another user
    def transfer_money(self, reciver_email, amount, user_objects):
        if amount <= 0:
            print("❌ Amount must be positive.")
            return
        amount_reciver = None
        for user in user_objects:
            if user.email == reciver_email:
                amount_reciver = user
                break
        if not amount_reciver:
            print("⚠️ reciver not found.")
        elif self.balance >= amount:
            self.balance -= amount
            amount_reciver.balance += amount
            self.transaction_history.append(
                f"Transferred ₹{amount} to {amount_reciver.name} 🔄"
            )
            amount_reciver.transaction_history.append(
                f"Received ₹{amount} from {self.name} 🔄"
            )
            print(f"✅ ₹{amount} transferred successfully to {amount_reciver.name} 🔄.")
        else:
            print("⚠️ Insufficient balance for transfer.")

    # Method to view transaction history
    def transaction_amounts(self):
        if not self.transaction_history:
            print("⚠️ No transactions yet.")
        else:
            print("📜 Transaction History:")
            for t in self.transaction_history:
                print(f"- {t}")


user_objects = [Account(user["user_id"], user["Name"], user["Password"], user["Email"], user["Balance"])for user in Bank.username]

# Main loop for user
while True:
    try:
        choice = int(
            input(
                "\n================ 🏦 DCKAP Bank  =================\n  \n1️⃣  Login  \n2️⃣  Signup  \n3️⃣  View \n4️⃣  Exit  \n   \nEnter your choice🚪:  "
            )
        )
    except ValueError:
        print("⚠️ Invalid choice. Please enter a correct option")
        continue

    # User Login
    if choice == 1:
        email = input("Enter an email: ")
        password = input("Enter a password: ")
        log_in_user = None

        # Authenticate user
        for user in user_objects:
            if user.email == email and user.password == password:
                log_in_user = user
                break
        # If login is successful
        if log_in_user:
            print(f"✅ Welcome {log_in_user.name}, you have logged in successfully.")

            # While loop for logged-in user
            while True:
                try:
                    print(f"\n================ 🤝 Welcome {log_in_user.name} DCKAP Bank 🏦 =================")
                    sub_choice = int(
                        input("\n1️⃣  Check Balance\n2️⃣  Deposit\n3️⃣  Withdraw\n4️⃣  Transfer Money\n5️⃣  Transaction History\n6️⃣  Logout \n   \nEnter your choice🚪: "))
                except ValueError:
                    print("Invalid choice. Please enter a number.")
                    continue

                # Sub-menu options check balance
                if sub_choice == 1:
                    log_in_user.check_balance()

                # Sub-menu options deposit amount
                elif sub_choice == 2:
                    try:
                        amount = float(input("Enter amount to deposit: "))
                        log_in_user.deposit_amount(amount)
                    except ValueError:
                        print("⚠️ Invalid amount.")

                # Sub-menu options withdraw amount
                elif sub_choice == 3:
                    try:
                        amount = float(input("Enter amount to withdraw: "))
                        log_in_user.withdraw_amount(amount)
                    except ValueError:
                        print("⚠️ Invalid amount.")

                # Sub-menu options transfer money
                elif sub_choice == 4:
                    reciver_email = input("Enter reviver email: ")
                    if log_in_user.email == reciver_email:
                        print("⚠️ You cannot transfer money to yourself.")
                        continue
                    try:
                        amount = float(input("Enter amount to transfer: "))
                        log_in_user.transfer_money(reciver_email, amount, user_objects)
                    except ValueError:
                        print("⚠️ Invalid amount.")

                # Sub-menu options transaction history
                elif sub_choice == 5:
                    log_in_user.transaction_amounts()

                # Sub-menu options logout
                elif sub_choice == 6:
                    print("⬅️ Back to Main Menu.")
                    break

                # Invalid sub-menu option
                else:
                    print("⚠️ Invalid input.Please select correct option.")
        # If login fails
        else:
            print("⚠️ Invalid username or password. Please try again.")
            continue
    # User Signup
    elif choice == 2:
        Bank.account_create(user_objects)
        
    # View users
    elif choice == 3:
        print("Users Available")
        for user in user_objects:
            print(user.view_user())

    # Exit the program
    elif choice == 4:
        print("🚪 Exit to DCKAP Bank 🏦")
        break
    

    # Invalid main menu option
    else:
        print("⚠️ Invalid input.Please select correct option.")
