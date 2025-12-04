## password
## right -> increasing
## left -> decreasing
## 0-99 spaces
## need something to remember position
## passing 0 needs to be adjusted
## we record the number of times we look at 0



# for instruction
# break instruction into letter and number [instruction[0], instruction[1:]]
# if instruction[0] == "R"
# iterate positively.. if number goes above 99 subtract 100
# else iterate negatively.. if number goes less than 0, add 100
# either way, catch if we settle on 0


# theres a problem where we settle on 0 and then immediately subtract

with open("../Inputs/2025_01/AOC_2025_01_PasswordInput.txt") as file:
    ################### PART TWO vvvvvvvvvv #########################
    cur_num = 50
    zero_tally = 0
    for line in file:
        clean_line = line.strip()
        letter = clean_line[0]
        numbers = int(clean_line[1:])
        
        if letter == "R":
            for i in range(numbers):
                cur_num += 1            
                if cur_num > 99: ## this gets adjusted to zero
                    cur_num -= 100
                    zero_tally += 1
                    # print(cur_num, "hit zero going R on", numbers )
        else:
            for i in range(numbers):
                cur_num -= 1
                if cur_num == 0:
                    zero_tally += 1
                    
                if cur_num < 0: ## this gets adjusted to 99
                    cur_num += 100
                                      


    print(zero_tally)
    ##6777 too high - we're overcounting somehow 
    # when we settle on 0 and then we go left, we immediately register it as "passing 0," despite the fact that we settled on it   
    # 6770 correct, the trick is that going right and passing 99 is a little different from going left and passing 0
    ## passing zero from the left means adjusting just like passing 99 from the right does
    ## the difference is that adjusting and tallying from the left will overcount if we've previously settled on 0
    ## if we settle on 0 from the right, and we go left to immediately pass 0 we'll double count that
















    ############## PART ONE vvvvvvvvvvv #################################################
    # cur_num = 50
    # zero_tally = 0
    # for line in file:
    #     clean_line = line.strip()
    #     letter = clean_line[0]
    #     numbers = int(clean_line[1:])
        
    #     if letter == "R":
    #         for i in range(numbers):
    #             cur_num += 1
    #             if cur_num > 99:
    #                 cur_num -= 100
    #     else:
    #         for i in range(numbers):
    #             cur_num -= 1
    #             if cur_num < 0:
    #                 cur_num += 100
        
    #     if cur_num == 0:
    #         zero_tally += 1
    # print(zero_tally)


        
