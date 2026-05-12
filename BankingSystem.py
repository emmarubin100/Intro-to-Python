# Name: Emma Rubin
# Assignment: Final Project
# Reflection:
# 1. I liked how this assignment combined everything we have learned up until this
# point. I really enjoyed writing a "menu" with functions for each option.
# 2. I struggled with saving the data to a file. I also struggled with the
# transaction history list and getting my code to match the sample output.
# 3. 
# This semester, I have learned the basics of Python coding. We began with beginner
# concepts such as assigning variables, using the print function, getting inputs,
# and doing simple calculations in Python. The Planetary Weights Code taught me how
# to take the user inputs and perform calculations,
# and then output them to the screen. I also learned about Boolean logic, and how
# it can be applied to a program. I learned how to write “for” and “while” loops and
# how to implement those into the Compounding Interest Code.  I also learned what
# files are, and how to output text to a file in the Paint Job Code.
# Lastly, I learned about lists and tuples, the difference between the two, and
# how each one is helpful in a program. 



# Open the file and use "w" to wrtie to the file. 

Transaction_HistoryER = open("TransactionHistoryER.txt", "w")
 

# Define the main function to guide the menu for the program.
# Assign variables for the balance and for the choice list which will
# keep track of transaction history. Use while True to keep the
# program running until 6 is entered. Use an if-elif loop to determine
# which menu option was chosen and use the related function. Break to end
# the program when option #6 is chosen. 


def main():

    fBalance_ER = 0
    sChoiceListER = []

    while True:
        
        print("Welcome to Emma's Python Mini Banking System")

        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit")

        Menu_OptionER = input("Choose an option (1-6): ")

        if Menu_OptionER == "1":

            fBalance_ER = Deposit(fBalance_ER, sChoiceListER)

        elif Menu_OptionER == "2":

            fBalance_ER = Withdraw(fBalance_ER, sChoiceListER)

        elif Menu_OptionER == "3":
        
            CheckBalance(fBalance_ER)
    
        elif Menu_OptionER == "4":

            TransactionHistory(sChoiceListER)
    
        elif Menu_OptionER == "5":

            fBalance_ER = InterestApplication(fBalance_ER, sChoiceListER)

        elif Menu_OptionER == "6":

            ProduceStatement()
            
            break

        else:
            print("Choose an option (1-6): ")



# Define PromptForInput to receive a float value.
# Perform data-validation using a while loop and "try:" to
# verify that the input is >0 and a number. 

def PromptForInput(prompt):

    fInputER = 1

    while True:

        try:
            fInputER = float(input(prompt))

            if fInputER <= 0:
                print('Enter a number that is > 0.')

            else:
                return fInputER
            
        except ValueError:
            print('Enter a number that is > 0.')


# Define the deposit function to recieve a float and add the value to the
# current balance. Print the new balance to the user. Write the data to the file
# created, and add the choice to the transaction history list created. 

def Deposit(fBalance_ER, sChoiceListER):
    
    
    DepositER = PromptForInput("Enter deposit amount: ")
    
    fBalance_ER += DepositER


    print("Deposit successful! New balance: $" + format(fBalance_ER, ",.2f"))
    

    Transaction_HistoryER.write(f"Deposited:    $ {DepositER}\n")

    sChoiceListER.append("Deposited:    $" + str(DepositER))


    return fBalance_ER

          
 # Define the withdraw function to receive a float value and subtract it from
 # the current balance. Display the updated balance. Write the information to
 # the file and add to the transaction history list. 

def Withdraw(fBalance_ER, sChoiceListER):
    
    
    WithdrawalER = PromptForInput("Enter withdrawal amount: ")

    if WithdrawalER > fBalance_ER:

        print("Insufficient funds.")

    else:
        
        fBalance_ER -= WithdrawalER

        print("Withdrawal successful! New balance: $" + format(fBalance_ER, ",.2f"))

        Transaction_HistoryER.write(f"Withdrew:    ${WithdrawalER}\n")

        sChoiceListER.append("Withdrew:      $" + str(WithdrawalER))


    return fBalance_ER


# Define the CheckBalance function to display the current balance to the user. 
    

def CheckBalance(fBalance_ER):

    
    print("Your current balance is: $" + format(fBalance_ER, ",.2f"))


    return fBalance_ER


# Define the TransactionHistory function to display the items
# added to the created list. 


def TransactionHistory(sChoiceListER):

    
    print("\nTransaction History:")

    print("+-------------------------------------------------------+")

    for item in sChoiceListER:
        print(item)
   

    print("+-------------------------------------------------------+")
    

# Define the InterestApplication function. Ask for interest rate and use
# the inputted value to calculate interest. Display the interest and the
# updated balance to the screen. Add this to the file and add to the
# transaction history list as well. 


def InterestApplication(fBalance_ER, sChoiceListER):

    Interest_RateER = PromptForInput("Enter interest rate: ")

    Interest_ER = (Interest_RateER / 100) / 12

    Total_InterestER = fBalance_ER * Interest_ER

    New_BalanceER = fBalance_ER + Total_InterestER
    

    print("Interest applied: " + format(Total_InterestER, ",.2f") + "! New Balance: $" + format(New_BalanceER, ",.2f"))
    

    Transaction_HistoryER.write(f"Interest:     ${Total_InterestER}\n")

    sChoiceListER.append("Interest:    $" + str(Total_InterestER))


    return New_BalanceER


# Define the ProduceStatement function which will print the exit message
# when the program is ended by the user.


def ProduceStatement():
    
    print("Thank you for using the banking system and Statement Generated. Goodbye!")

    
# Call the main.

main()    

# Close the file created. 

Transaction_HistoryER.close()
