# Name: Emma Rubin
# Assignment: Real Estate with Lists
# Reflection:
# 1. I liked how this assignment taught me how to utilize new built-in functions in python
# and understand how lists can be helpful in a program. 
# 2. I struggled with writing the "getMedian" function and figuring out how to
# determine whether the list entered was odd or even. 
# 3. A list is a data set that contains multiple data items. Lists can be changed
# throughout a program, for example, by adding to or reorganizing them. They are enclosed in brackets
# and each individual item is seperated by a comma. 
# 4. A list could have been used in our Grade Analyzer project. Instead of storing each
# individual grade as its own variable, we could have added the grades to one list
# to simplify the program. 





# Define the "getFloatInput" function to receive a prompt for user input and return a float value.
# Assign a variable for fInput then use a while loop to perform data validation to ensure that it
# is a numeric, positive value and outputs an error message if not. 

def getFloatInput(prompt):

    fInputER = 1

    while True:

        try:
            fInputER = float(input(prompt))

            if fInputER <= 0:
                print('Input a number that is greater than 0.')

            else:
                return fInputER
            
        except ValueError:
            print('Input a number that is greater than 0.')
    


# Define the "getMedian" function which will find the median. Use "len" to identify the number of
# values in the list. Use loop to determine if the number of entries in the list is odd or even.
# If the number is odd, use the middle value. If the number is even,
# average the entry and the entry before for the median. 

def getMedian(ValuesList):

    LengthER = len(ValuesList)

    MiddleER = LengthER // 2

    if LengthER % 2 == 1:

        return ValuesList[MiddleER]
    
    else:

        return (ValuesList[MiddleER - 1] + ValuesList[MiddleER]) / 2.0


# Define the main function. First assign the list as an empty variable. Use a while loop to
# get the first input using the getFloatInput function. Use 'append' to add the
# value to the list. Prompt the user to enter 'y' or 'n'
# and break the program if 'n' is entered. When 'y' is entered, continue the loop.  


def main():

    fValuesListER = []


    while True:
    
        
        fValuesER = getFloatInput("Enter property sales value: ")
        
        fValuesListER.append(fValuesER)
        
        sUserAnswerER = input('Enter another value Y or N: ')

        if sUserAnswerER == 'N' or sUserAnswerER == 'n': 
            break
           
# Use "sort" to sort the list from lowest to highest values. Assign an index variable to
# identify an item in the list. Use 'len' to determine the number of items in the list.
# Use a for loop to display and number each property value from lowest to highest. 

    fValuesListER.sort()
    IndexER = 0
    ListLengthER = len(fValuesListER)

    for fValuesER in fValuesListER:
        print(f"Property", (IndexER + 1),": $", format(fValuesER, ",.2f"))
        IndexER += 1

# Calculate all of the values needed utilizing the "max", "min", "sum" built in python
# functions. Calculate average by dividing the sum by the length of the list.
# Use the "getMedian" function to calulate the median. Multiply the total by 0.03 for
# the total commission. 

    
    fMinER = min(fValuesListER)
    fMaxER = max(fValuesListER)
    fTotalER = sum(fValuesListER)
    fAverageER = fTotalER / len(fValuesListER)
    fMedianER = getMedian(fValuesListER)
    fCommissionER = fTotalER * 0.03


# Use the "print" function to display the calulations to the user.
# Use "format" to display values with thousands seperator and two decimal points. 


    print('Minimum:     $', (format(fMinER, ",.2f")))
    print('Maximum:     $', (format(fMaxER, ",.2f")))
    print('Total:       $', (format(fTotalER, ",.2f")))
    print('Average:     $', (format(fAverageER, ",.2f")))
    print('Median:      $', (format(fMedianER, ",.2f")))
    print('Commission:  $', (format(fCommissionER, ",.2f")))

# Call the main function.  

main()

        

