

# Named Constants

fPI = 3.14
fGALLONS_FACTOR = 7.5


# Get inputs for circle or square pools.

sPoolType = input("Is your pool 'S'for square or 'C' for circular?: ")


if sPoolType == "C":
   fDiameter = float(input('What is the diameter of the pool in feet?: '))
elif sPoolType == "S":
   fLength = float(input('What is the length of the pool in feet?: '))
   fWidth = float(input('What is the width of the pool in feet?: '))
else:
    print("You must enter a 'C' or 'S'.")


# Calculate average depth here because depths are needed for both types of pools.

fDepth1 = float(input('What is the depth of the shallow end in feet?: '))
fDepth2 = float(input('What is the depth of the deep end in feet?: '))
fAverage_Depth = (fDepth1 + fDepth2) / 2


# Calculate

if sPoolType == "C":
    fRadius = fDiameter / 2
    fCircumference = fPI * fRadius * fRadius
    fCubic_Feet = fCircumference * fAverage_Depth
    fTotal_Gallons = fCubic_Feet * fGALLONS_FACTOR


elif sPoolType == "S":
    fCubic_Feet = fLength * fWidth * fAverage_Depth
    fTotal_Gallons = fCubic_Feet * fGALLONS_FACTOR
    

 # Output the number of gallons.

 
print('The total gallons in the pool is: ', format((fCubic_Feet * 7.5)), 'gallons')
