# Name: Emma Rubin
# Assignment: Grade Analyzer
# Reflection:
# 1. I liked how this assignment had many steps and it is the longest and
#    most intricate code I have written yet. 
# 2. I struggled with trying to only code the average calculation one time
#    for both scenarios of dropping the lowest grade or not. 
# 3. I figured out how to drop the lowest grade by first using 3 if-statements
#    to compare the four scores against eachother to determine the lowest
#    value and assign it to a variable. Then I used an if-elif-else statement to
#    assign a denominator variable of 4.0 and created a grade sum variable for all
#    four grades if "N" was inputted. Then I assigned a demoninator value of 3.0 and
#    subtracted the lowest grade from the grade sum if "Y" was inputted. By doing
#    so, it allowed me to only caculate the average once. 
# 4. Three things I learned on this assignment are:
#    - To use "or" instead of "and" so that if any one of the grades is 0 or less
#      the error statement was displayed. When using "and" the code will test if
#      all of the variables are 0 or less.
#    - I learned to assign a different grade sum and denominator if "Y"
#      or "N" was answered to allow me to calculate the average once. 
#    - I learned how to use an if-elif statement to assign a letter grade to the
#      average score. 



# Prompt the user for their name and store it as a variable.

sName_ER = input('Name of person that we are calculating the grades for: ')



# Prompt the user for their four test scores and convert to integers.

iGrade1_ER = int(input('Test 1: '))
iGrade2_ER = int(input('Test 2: '))
iGrade3_ER = int(input('Test 3: '))
iGrade4_ER = int(input('Test 4: '))



# Ask the user if they would like to drop the lowest grade. 

sDrop_Lowest_ER = (input("Do you wish to Drop the Lowest Grade Y or N? "))



# Use an if statement to determine if any of the grades are less than or equal to 0,
# and display an error message and exit the program if so. 

if iGrade1_ER <= 0 or iGrade2_ER <= 0 or iGrade3_ER <= 0 or iGrade4_ER <= 0:
    print('Test scores must be greater than 0.')
    exit()


    
# Determine the lowest grade and assign it to a variable using if statements to compare the grades.

iLowest_Grade_ER = iGrade1_ER

if iGrade2_ER < iLowest_Grade_ER:
    iLowest_Grade_ER = iGrade2_ER
    
if iGrade3_ER < iLowest_Grade_ER:
    iLowest_Grade_ER = iGrade3_ER
    
if iGrade4_ER < iLowest_Grade_ER:
    iLowest_Grade_ER = iGrade4_ER



# Use and if-elif-else statement to determine the grade sum and demoninator depending 
# on if user wanted to drop the lowest grade or not.
# Display an error message and exit the program if neither Y or N was entered.


if sDrop_Lowest_ER == 'N':
    iGrade_Sum_ER = iGrade1_ER + iGrade2_ER + iGrade3_ER + iGrade4_ER
    fDenominator_ER = 4.0
elif sDrop_Lowest_ER == 'Y':
    iGrade_Sum_ER = (iGrade1_ER + iGrade2_ER + iGrade3_ER + iGrade4_ER) - iLowest_Grade_ER
    fDenominator_ER = 3.0 
else:
    print('Enter Y or N to Drop the Lowest Grade.')
    exit()



# Calculate the average grade and display, rounded to one decimal point.


fGrade_Average_ER = iGrade_Sum_ER / fDenominator_ER

print(sName_ER, "'s test average is: ", format(fGrade_Average_ER, ".1f"))




# Use if-elif statments to determine what letter grade the average score is
# and display grade to user. 

if fGrade_Average_ER >= 97.0:
    print("Letter Grade for the test is: A+")
elif fGrade_Average_ER >= 94.0 and fGrade_Average_ER <= 96.9:   
    print("Letter Grade for the test is: A")
elif fGrade_Average_ER >= 90.0 and fGrade_Average_ER <= 93.9:  
    print("Letter Grade for the test is: A-")
elif fGrade_Average_ER >= 87.0 and fGrade_Average_ER <= 89.9:  
    print("Letter Grade for the test is: B+")
elif fGrade_Average_ER >= 84.0 and fGrade_Average_ER <= 86.9:  
    print("Letter Grade for the test is: B")
elif fGrade_Average_ER >= 80.0 and fGrade_Average_ER <= 83.9:  
    print("Letter Grade for the test is: B-")
elif fGrade_Average_ER >= 77.0 and fGrade_Average_ER <= 79.9:  
    print("Letter Grade for the test is: C+")
elif fGrade_Average_ER >= 74.0 and fGrade_Average_ER <= 76.9:  
    print("Letter Grade for the test is: C")
elif fGrade_Average_ER >= 70.0 and fGrade_Average_ER <= 73.9:  
    print("Letter Grade for the test is: C-")
elif fGrade_Average_ER >= 67.0 and fGrade_Average_ER <= 69.9:  
    print("Letter Grade for the test is: D+")
elif fGrade_Average_ER >= 64.0 and fGrade_Average_ER <= 66.9:  
    print("Letter Grade for the test is: D")
elif fGrade_Average_ER >= 60.0 and fGrade_Average_ER <= 63.9:  
    print("Letter Grade for the test is: D-")
elif fGrade_Average_ER >= 0 and fGrade_Average_ER <= 59.9:  
    print("Letter Grade for the test is: F")

