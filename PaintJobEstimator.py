# Name: Emma Rubin
# Assignment: Paint Estimator 
# Reflection:
# 1. I liked learning how to output the data to a file
#    and practicing defining functions in this assignment. 
# 2. I struggled with defining the main function and working
#    with so many variables. 
# 3. A function is a way to simplify a code by grouping series of
#    statements to perform specific tasks. 
# 4. Two reasons to code functions are:
#    - Functions allow multiple coders to each work on one piece of
#    a larger code.
#    - Functions make the code more simple to read and less repetitive. 



# Define the main function and use the function "getFloatInput" to ask the
# user to input the wall space, paint price, feet per gallon, labor hours,
# and labor charge. Also ask user to input the state and their last name
# and store as variables. 

def main():

    Square_FeetER = getFloatInput("Enter wall space in square feet: ") 
    fPaint_PriceER = getFloatInput("Enter paint price per gallon: ")
    Feet_Per_GallonER = getFloatInput("Enter feet per gallon: ")
    Labor_HoursER = getFloatInput("How many labor hours per gallon: ")
    Labor_ChargeER = getFloatInput("Labor charge per hour: ")

    sStateER = input("State job is in: ")
    sLastNameER = input("Customer Last Name: ")


# Use the functions coded to calcuate the ouputs. 

    iGallonsER = getGallonsOfPaint(Square_FeetER, Feet_Per_GallonER)
    LaborHoursER = getLaborHours(Labor_HoursER, iGallonsER)
    fPaint_PriceER = getPaintCost(iGallonsER, fPaint_PriceER)
    LaborCostER = getLaborCost(LaborHoursER, Labor_ChargeER)
    fTaxER = getSalesTax(sStateER)
    fTotalCost, fTaxER = showCostEstimate(fPaint_PriceER, LaborCostER, fTaxER)
    filenameER = sLastNameER + "_PaintJobOutput.txt"

# Open the file created and use "w" to write the outputs to the file. 
    
    outfile = open(filenameER, "w")
    
# Write the outputs to the file and use '\n' to write each
# output on a new line. 

    outfile.write('Gallons of paint: ' + str(iGallonsER) + '\n')
    outfile.write('Hours of Labor: '+ str(LaborHoursER) + '\n')
    outfile.write('Paint charges: $' + format(fPaint_PriceER, ",.2f")+ '\n')
    outfile.write('Labor charges: $' + format(LaborCostER, ",.2f") + '\n')
    outfile.write('Tax: $' + (format(fTaxER, ",.2f") + '\n'))
    outfile.write('Total cost: $' + format(fTotalCost, ",.2f")+ '\n')


 # Close the file.
 
    outfile.close()

# Print the outputs to the screen. Format with thousands seperator and
# two decimal points when applicable. 

    print('Gallons of paint: ', iGallonsER)
    print('Hours of Labor: ', LaborHoursER) 
    print('Paint charges: $',format(fPaint_PriceER, ",.2f"))
    print('Labor charges: $', (format(LaborCostER, ",.2f")))
    print('Tax: $', (format(fTaxER, ",.2f")))
    print('Total cost: $', format(fTotalCost, ",.2f"))
    print("File: ", filenameER, "was created.")
    
    
# Define the getFloatInput function to ask user for inputs and to
# perform data validation. Display error messages when the value entered
# is not positive or numeric and prompt user for input again. 

def getFloatInput(prompt):
    fInput = 1

    while True:

        try:
            iInput = float(input(prompt))

            if iInput <= 0:
                print('Error: Values must be numeric and greater than 0.')          

            else:
                return iInput
            
        except ValueError:

             print('Error: Values must be numeric and greater than 0.')

# Write "import math" to utilize math.ceil (rounds up to the nearest integer)
# to calculate the whole gallons of paint needed in the getGallonsOfPaint function. 

import math

def getGallonsOfPaint(Square_FeetER, Feet_Per_GallonER):

    iGallonsER = math.ceil(Square_FeetER / Feet_Per_GallonER)
    return iGallonsER


# Define the getLaborHours function.


def getLaborHours(Labor_HoursER, iGallonsER):
    
    return Labor_HoursER * iGallonsER

# Define the getLaborCost function.
 
def getLaborCost(fHoursER, Labor_ChargeER):

    return fHoursER * Labor_ChargeER 
    
# Define the getPaintCost function.     

def getPaintCost(iGallonsER, fPaint_PriceER):

    Total_Paint_CostER = iGallonsER * fPaint_PriceER
    return Total_Paint_CostER

# Define the getSalesTax function which will return the
# sales tax for whichever state the user entered. 

def getSalesTax(sStateER):

    if sStateER == "MA":
        return 0.0625
    elif sStateER == "CT":
        return 0.06
    elif sStateER == "ME":
        return 0.085
    elif sStateER == "R
        return 0.07
    elif sStateER == "VT":
        return 0.06
    else:
        return 0.0
        
# Define the showCostEstimate function.  

def showCostEstimate(Total_Paint_CostER, LaborCostER, fSales_TaxER):

    fTaxER = fSales_TaxER * (Total_Paint_CostER + LaborCostER)
    fTotalCost = Total_Paint_CostER + LaborCostER + fTaxER

    return fTotalCost, fTaxER

# Call the main. 

main()


