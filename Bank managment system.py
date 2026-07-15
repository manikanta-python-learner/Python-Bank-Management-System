class BankAccount:
    # Initialize the account object with holder name, number, and balance
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
        
    # Display account details
    def display(self):
        print("👤 Account Holder: ", self.account_holder)
        print("🔢 Account Number: ", self.account_number)
        print("💰 Balance: ₹", self.balance)
        
    # Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("✅ Amount Deposited Successfully 💸")
        else:
            print("⚠️ Invalid deposit amount 🚫")

    # Withdraw method
    def withdraw(self, amount):
        # Check if there are sufficient funds before subtracting
        if self.balance >= amount:
            self.balance -= amount
            print("✅ Amount Withdrawn Successfully 🏧")
            print("💰 Current Balance: ₹", self.balance)
        else:
            print("❌ Insufficient Balance 🚫")
        
# Global list to store all created accounts
accounts = []

def menu():
    # Display the main menu
    print("=" * 50)
    print("         🏦 BANK MANAGEMENT SYSTEM 🏦")
    print("=" * 50)
    print("\n")
    print("1️⃣ Create Account 🆕")
    print("2️⃣ View Account 👁️")
    print("3️⃣ Deposit Money 💵")
    print("4️⃣ Withdraw Money 🏧")
    print("5️⃣ Search Account 🔍")
    print("6️⃣ Count Accounts 🧮")
    print("7️⃣ Save Data 💾")
    print("8️⃣ Load Data 📂")
    print("9️⃣ Exit 🚪")
    
while True:
    menu()
    choice = input("\n🎯 Choose Option To Continue Our bank service: ")
    
    if choice == "1":
        # Create a new account
        account_holder = input("✍️ Enter Your Name To Create Account: ")
        account_number = int(input("🔢 Please Choose Your Account Number: "))
        balance = int(input("💰 Please Enter Initial Balance: "))
        
        # Instantiate the BankAccount class and add it to the list
        account = BankAccount(account_holder, account_number, balance)
        accounts.append(account)
        print("🎉 Account Created Successfully ✅")
        
    elif choice == "2":
        # Display all accounts
        if len(accounts) == 0:
            print("📭 No Accounts found ❌")
        else:
            print("\n📋 ----- Account Details ----- 📋")
            for account in accounts:
                account.display()
                print("-" * 30)
        
    elif choice == "3":
        # Deposit money into an existing account
        account_number = int(input("🔢 Enter Account Number: "))
        found = False

        for account in accounts:
            if account.account_number == account_number:
                print("\n✅ Account Found 👤")
                amount = int(input("💵 Enter Deposit Amount: "))
                account.deposit(amount)
                print("💰 Current Balance: ₹", account.balance)
                found = True
                break
        
        if not found:
            print("❌ Account Not Found 🤷‍♂️")
            
    elif choice == "4":
        # Withdraw money from an existing account
        account_number = int(input("🔍 Enter Account Number To Search: "))
        found = False
        
        for account in accounts:
            if account.account_number == account_number:
                print("\n✅ Account Found 👤")
                amount = int(input("🏧 Enter Withdraw Amount: "))
                account.withdraw(amount)
                found = True
                break

        if not found:
            print("❌ Account Not Found 🤷‍♂️")
                 
    elif choice == "5":
        # Search and display a specific account
        account_number = int(input("🔍 Enter Account Number To Search: "))
        found = False

        for account in accounts:
            if account.account_number == account_number:
                print("\n✅ Account Found 👤")
                account.display()
                found = True
                break

        if not found:
            print("❌ Account Not Found 🤷‍♂️")
        
    elif choice == "6":
        # Print total number of accounts in the list
        print("🧮 Total Accounts:", len(accounts))
                
    elif choice == "7":
        # Save accounts to a text file
        with open("Account.txt", "w") as file:
            for account in accounts:
                # Save data as comma-separated values
                file.write(f"{account.account_holder},{account.account_number},{account.balance}\n")
        print("💾 Data Saved Successfully ✅")
        
    elif choice == "8":
        # Load accounts from a text file
        try:
            accounts.clear() # Clear current list before loading
            with open("Account.txt", "r") as file:
                for line in file:
                    # Split the line by commas and recreate the object
                    account_holder, account_number, balance = line.strip().split(",")
                    account = BankAccount(account_holder, int(account_number), int(balance))
                    accounts.append(account)
            print("📂 Data Loaded Successfully ✅")
        except FileNotFoundError:
            # Prevent the program from crashing if the file hasn't been created yet
            print("⚠️ No saved data found. Please save data first. ❌")
        
    elif choice == "9":
        # Exit the application
        print("🙏 Thank You For Choosing My Bank! Goodbye! 👋")
        break 
    
    else:
        # Handle invalid menu inputs
        print("⚠️ Invalid Choice. Please try again. ❌")