# Program Name: Gas Cost Calculator.py
# Author: Alisha
# Date: 10/05/2025
# Description: This program calculates the cost of gas to drive 20, 75, and
#              500 miles based on the user's car miles per gallon (mpg) and
#              the gas price per gallon.
# input: Car's miles per gallon (mpg), gas price per gallon
# output: Gas cost for driving 20, 75, and 500 miles (formatted to 2 decimals)

# -------------------- Sample Run --------------------
#Enter car's miles per gallon (mpg): 30
#Enter the gas price per gallon: 4.00
#Gas cost for 20 miles:  2.67
#Gas cost for 75 miles:  10.00
#Gas cost for 500 miles:  66.67
# ----------------------------------------------------

#Constants
MILES1 = 20
MILES2 = 75
MILES3 = 500

#Variables
mpg = 0.0
gasprice = 0.0
cost20 = 0.0
cost75 = 0.0
cost500 = 0.0

mpg = float(input("Enter car's miles per gallon (mpg): "))
gasprice = float(input("Enter the gas price per gallon: "))

cost20 = (MILES1 / mpg) * gasprice
cost75 = (MILES2 / mpg) * gasprice
cost500 = (MILES3 / mpg) * gasprice

print("Gas cost for 20 miles: ", format(cost20, ".2f"))
print("Gas cost for 75 miles: ", format(cost75, ".2f"))
print("Gas cost for 500 miles: ", format(cost500, ".2f"))
