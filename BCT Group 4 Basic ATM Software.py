#BCT Group 4 Basic ATM Software
print("WELCOME TO FIRST CITY MONUMENT BANK!")
print("DEAR CUSTOMER, BEWARE OF CALLS, EMAILS AND SMS ASKING FOR PERSONAL INFO, FCMB WILL NEVER CALL TO ASK FOR YOUR PIN, BVN OR ACCOUNT DETAILS.")
print("Create your user account.")

userAccount = ("Ozegbe Michelle.I");
userAccount = input("ENTER YOUR NAME:")
userAddress = input("ENTER YOUR ADDRESS:")
phone_no =int(input("ENTER YOUR PHONE NUMBER"))

if userAccount == "Ozegbe Michelle.I":
    print("Your account number is: 2345678106")
    print("Your default account is SAVINGS")
    print("Your account has been successfully set up!")
else:
    print("Your account number is: 789054783")
    print("Your default account is CURRENT")
    print("Your account has been successfully set up!")

Pin = 1124;
account_balance = 50000

Pin = int(input('Please enter a four-digit pin:'));

if Pin == 1124:
    Pin = print(int(input('Please update your pin:')));

    print('Welcome to FCMB, BCT Group 4!');

    input("TYPE 'CASH TRANSACTIONS' TO PROCEED TO TRANSACTION MENU:")
    answer1= "CASH TRANSACTIONS"
    print("CASH TRANSACTIONS")
    userchoice = print("D: Deposit Cash  W: Withdraw Cash  C: Check Balance ")
    userchoice = input("Select your mode of transaction:")
    if userchoice == "W":
        userwithdraw1 = print("Select the WITHDRAWAL account: (CURRENT), (SAVINGS), (CREDIT)")
        answer1 =input("WITHDRAWAL account:")
        userwithdraw1 = input("Enter the amount you would like to withdraw:")
        print(userwithdraw1, "$ has been withdrawn from your account.")
        def useraccountbalance(account_balance, userwithdraw1):
                    return int(account_balance) - int(userwithdraw1)

        print("Your account balance is now $",useraccountbalance(account_balance, userwithdraw1))

        userexit = input("Would you like to continue? YES/NO: ")

        if userexit != "NO":
            userchoice1 = print("What other transactions would you like to make? D: Deposit Cash  C: Check Balance")
            userchoice1 = input("Select your mode of transaction:")

            if userchoice1 == "D":
                userdeposit1 = input("Enter the amount you would like to deposit:")
                print(userdeposit1, "$ has been deposited into your account!")
                def useraccountbalance(userdeposit1, account_balance):
                    return int(userdeposit1) + int(account_balance)

                print("Your account balance is now $",useraccountbalance(userdeposit1, account_balance))

                userexit = input("Would you like to continue? YES/NO: ")

                if userexit != "NO":
                    print("CHECK YOUR BALANCE HERE.")
                    Pin = int(input("Enter Pin: "))
                    Pin = 3456;
                    if Pin == 3456:
                      print("PIN verified.")
                      print("Your account balance is: $", useraccountbalance(userdeposit1, account_balance))
                      userexit = input("Would you like to continue? ")
                      print("Thank you for choosing FCMB!")
                    else:
                      print("Incorrect PIN. Access denied.")

                      userexit = input("Would you like to continue? ")
                      print("Thank you for choosing FCMB!")
                else:
                    print("Thank you for choosing FCMB!")

        else:
           print("Thank you for choosing FCMB!")  
                
      
                
    elif userchoice == 'D':
        userdeposit2 = input("Enter the amount you would like to deposit:")
        print(userdeposit2, "$ has been deposited into your account!")
        def useraccountbalance(userdeposit2, account_balance):
            return int(userdeposit2) + int(account_balance)

        print("Your account balance is now $",useraccountbalance(userdeposit2, account_balance))

        userexit = input("Would you like to continue? YES/NO: ")

        if userexit != "NO":
            userchoice2 = print("What other transactions would you like to make? W: Withdraw Cash C: Check Balance")
            userchoice2 = input("Select your mode of transaction:")

            if userchoice2 == "W":
                userwithdraw2 = print("Select the WITHDRAWAL account: (CURRENT), (SAVINGS), (CREDIT)")
                answer2 =input("WITHDRAWAL account:")
                userwithdraw2 = input("Enter the amount you would like to withdraw:")
                print(userwithdraw2, "$ has been withdrawn from your account.")
                def useraccountbalance(account_balance, userwithdraw2):
                    return int(account_balance) - int(userwithdraw2)

                print("Your account balance is now $",useraccountbalance(account_balance, userwithdraw2))

                userexit = input("Would you like to continue? YES/NO: ")
                if userexit != "NO":
                    print("CHECK YOUR BALANCE HERE.")
                    Pin = int(input("Enter Pin: "))
                    Pin = 3456;
                    if Pin == 3456:
                       print("PIN verified.")
                       print("Your account balance is: $", useraccountbalance(account_balance, userwithdraw2))
                       userexit = input("Would you like to continue? ")
                       print("Thank you for choosing FCMB!")
                    else:
                       print("Incorrect PIN. Access denied.")

                       userexit = input("Would you like to continue? YES/NO: ")
                       print("Thank you for choosing FCMB!")

        else:
            print("Thank you for choosing FCMB! ")
             

        

    if userchoice == 'C':

        print("CHECK YOUR BALANCE HERE.")
        Pin = int(input("Enter Pin: "))
        Pin = 3456;
        if Pin == 3456:
            print("PIN verified.")
            print("Your account balance is: $", account_balance)
        else:
            print("Incorrect PIN. Access denied.")

        userexit = input("Would you like to continue? YES/NO: ")

        if userexit != "NO":
            userchoice3 = print("What other transactions would you like to make? D: Deposit Cash  W: Withdraw Cash")
            userchoice3 = input("Select your mode of transaction:")

            if userchoice3 == "D":
                 userdeposit3 = input("Enter the amount you would like to deposit:")
                 print(userdeposit3, "$ has been deposited into your account!")
                 def useraccountbalance(userdeposit3, account_balance):
                    return int(userdeposit3) + int(account_balance)

                 print("Your account balance is now $",useraccountbalance(userdeposit3, account_balance))

                 userexit = input("Would you like to continue? ")

                 if userexit != "NO":
                     userwithdraw3 = print("Select the WITHDRAWAL account: (CURRENT), (SAVINGS), (CREDIT)")
                     answer3 =input("WITHDRAWAL account:")
                     userwithdraw3 = input("Enter the amount you would like to withdraw:")
                     print(userwithdraw3, "$ has been withdrawn from your account.")
                     def useraccountbalance(account_balance, userwithdraw3):
                         return int(account_balance) - int(userwithdraw3)

                     print("Your account balance is now $",useraccountbalance(account_balance, userwithdraw3))

                     userexit = input("Would you like to continue? ")
                     print("Thank you for choosing FCMB!")

                 else:
                     print("Thank you for choosing FCMB!") 
      
            

     


    
