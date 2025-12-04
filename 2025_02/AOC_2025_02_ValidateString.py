## input formatted as one long string broken apart into ID's by commas. Each ID has two parts
## invalid IDs are made up of some sequence (1,) repeated twice -- both first-last id can be invalid
## edge case: none of the numbers have leading zeros
## Importantly, its the range we're checking 11-22 is checking every number from 11 to 22 inclusive
## we have to verify each number in that range. The whole number will be two repeats
## the end of the number should match 


##Assuming num_1 is first part of range and num_2 is second
## for num in range(num_1, num_2 + 1):
##  convert num to string so we can subscript
##  #pt_1 = 0 pt_2 = 0 + 1
## check sure its more than one long so pt_2 isnt an error -- if its only one we can bail and not count it
## 

# ../Inputs/2025_02/AOC_2025_02_ValidateStringInput.txt
with open("../Inputs/2025_02/AOC_2025_02_ValidateStringInput.txt") as file:
    pass