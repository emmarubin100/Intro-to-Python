# Name: Emma Rubin
# Assignment: Planetary Weights
# Reflection:
# 1. I liked being able to test my own weight on different planets with the code I wrote in this assignment.
# 2. I struggled with getting the sample output lined up initially.
# 3. Three things I learned on this assignment:
#    1. Making the spacing after the "Weight on..." equal, will in turn make the sample output lined
#       up because the planets have different length names.
#    2. When naming constants, it should be written in all uppercase letters because it infers that the variable
#       is not intended to be changed in this code.
#    3. Utilizing the format (10.2f) will output the results with 10 spaces and 2 decimal points.  

# 1. Declare named constants:

nMERCURY_SGF = 0.38

nVENUS_SGF = 0.91

nMOON_SGF = 0.165

nMARS_SGF = 0.38

nJUPITER_SGF = 2.34

nSATURN_SGF = 0.93

nURANUS_SGF = 0.92

nNEPTUNE_SGF = 1.12

nPLUTO_SGF = 0.066

# 2. Input name and weight and convert weight to a float value.

sNameEnteredER = input('What is your name?: ')

fWeightEnteredER = float(input('What is your weight?: '))

# 3. Output values by multiplying by each planet's Surface Gravity Factor:
                
print(sNameEnteredER, "here are your weights on our Solar System's planets:")

print("Weight on Mercury: " + format(fWeightEnteredER * nMERCURY_SGF, '10.2f'))
               
print("Weight on Venus:   " + format(fWeightEnteredER * nVENUS_SGF, '10.2f'))

print("Weight on our Moon:" + format(fWeightEnteredER * nMOON_SGF, '10.2f'))

print("Weight on Mars:    " + format(fWeightEnteredER * nMARS_SGF, '10.2f'))

print("Weight on Jupiter: " + format(fWeightEnteredER * nJUPITER_SGF, '10.2f'))

print("Weight on Saturn:  " + format(fWeightEnteredER * nSATURN_SGF, '10.2f'))

print("Weight on Uranus:  " + format(fWeightEnteredER * nURANUS_SGF, '10.2f'))

print("Weight on Neptune: " + format(fWeightEnteredER * nNEPTUNE_SGF, '10.2f'))

print("Weight on Pluto:   " + format(fWeightEnteredER * nPLUTO_SGF, '10.2f'))
