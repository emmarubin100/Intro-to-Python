# Name: Emma Rubin
# Assignment: Compound Loops
# Reflection:
# 1. I liked utilizing the "try" function for the first time in this assignment.
# 2. I struggled with choosing which loop to use at times, and writing the
# equations correctly to get the sample outputs.
# A "while" loop is a condition-controlled loop and it will continue to repeat
# while the condition remains true. A "for" loop is a count-controlled loop
# meaning it will repeat however many times you tell it to.
# 3. In this assignment, I used both while and for loops, and I used nested loops within them.
# I used the 'while' loops to perform data validation, and I used a 'for' loop to identify a range
# to compound the interest for the given number of months. I also used another 'while' loop to determine
# the number of months to reach the goal amount because we don't know how many months it will take. 
# 4. There are a total of 5 loops in my code.
# 5. Three things I learned on this assignment are:
#    - How to use the "try" and "ValueError" functions to validate that the data entered
#      was a positive and numeric value, and to prompt the user again if the data entered was not valid. 
#    - How to use an inputted variable in a range.   
#    - I realized that I had to state "Account_BalanceER = Original_DepositER" again to reset
#      the values before I could compute the months until goal. 




# Prompt the user for their Original Deposit value, and display an error message if it is 0 or less
# or if it is not a numeric value. Ask for input again after error message.
# Convert input to a float value. 

Original_DepositER = 0

while Original_DepositER <= 0 :

  try :
    Original_DepositER = float(input('What is the Original Deposit (positive value): '))

    if Original_DepositER <= 0 :
        print("Input must be a positive numeric value")

  except ValueError:
    print("Input must be a positive numeric value")

# Prompt the user for their Interest Rate value, and display an error message if it is 0 or less
# or if it is not a numeric value. Ask for input again after error message.
# Convert input to a float value.

Interest_RateER = 0 

while Interest_RateER <= 0 :

  try :
    Interest_RateER = float(input('What is the Interest Rate? (positive value): '))

    if Interest_RateER <= 0 :
        print("Input must be a positive numeric value")

  except ValueError:
    print("Input must be a positive numeric value")

# Prompt the user for the Number of Months interest will be compounded, and display an error
# message if it is 0 or less or if it is not a numeric value. Ask for input again after error
# message. Convert input to a integer value.

MonthsER = 0 

while MonthsER <= 0 :

  try :
    MonthsER = int(input('What is the Number of Months (positive value): '))

    if MonthsER <= 0 :
        print("Input must be a positive numeric value")

  except ValueError:
    print("Input must be a positive numeric value")


# Set Goal_AmountER variable to -1 since 0 is accepted. Prompt the user for their Goal Amount,
# and display an error message if it is less than 0 or if it is not a numeric value.
# Ask for input again after error message. Convert input to a float value.
 


Goal_AmountER = -1

while Goal_AmountER < 0 :

  try :
    Goal_AmountER = float(input('What is the Goal Amount (can enter 0 but not negative): '))
    
    if Goal_AmountER < 0 :
        print("Input must be 0 or greater")

  except ValueError:
    print("Input must be 0 or greater")



# Compute the Monthly Interest Rate by dividing the entered Interest Rate by 100
# to get a decimal value and then dividing by 12 months. 


Monthly_RateER = (Interest_RateER / 100) / 12


# Assign an Account Balance variable and start with the Original Deposit entered. 

Account_BalanceER = Original_DepositER


# Assign a month variable and create a range up to the months compounded variable entered by the user.
# Calculate the account balance for each month. Display the account balance for each month,
# formatted with a thousands seperator and two decimal points. 

iMonthER = 1

for iMonthER in range(1, MonthsER + 1) :
    Account_BalanceER =  Account_BalanceER + (Account_BalanceER * Monthly_RateER)
    print('Month: ', iMonthER, 'Account Balance is: $', format(Account_BalanceER, ",.2f"))


# Assign a Months Until Goal Variable. Use an if loop to determine if the goal amount entered was above 0.
# Reset the Account Balance back to the original deposit.
# Use a while loop to compute the compound interest again, for as long as the account balance is
# less than the goal amount.
# Use "Months_Until_GoalER += 1" to keep track of how many times the loop runs.
# Display the results of how many times the loop ran and format the goal amount entered with
# a thousands seperator and two decimal points.


Months_Until_GoalER = 0


if Goal_AmountER > 0:
    Account_BalanceER = Original_DepositER

    while Account_BalanceER < Goal_AmountER:
        Account_BalanceER = Account_BalanceER + (Account_BalanceER * Monthly_RateER)
        Months_Until_GoalER += 1

    print('It will take: ', Months_Until_GoalER, 'months to reach the goal of $', format(Goal_AmountER, ",.2f"))








