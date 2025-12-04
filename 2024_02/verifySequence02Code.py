## each line should be either decreasing or increasing fully
## adjacent nums should differ by between 1 and 3 - any less or more is fail

## count the number that succeed given above

with open('../Inputs/verifySequence02Input.txt') as file:
    num_success = 0
    # if we see an error after two advances, we bring pt_1 back, then we just tally +/-
    for line in file: # for line in file normally
        line_list = [int(x) for x in line.strip().split()]
        succ = False
        #13425
        for i in range(len(line_list)):
            if succ == True:
                break # we've already found succ
            new_line = line_list[:i] + line_list[i+1:] # try removing one of any of these if it fails
            pt_1 = 0
            pt_2 = 1
            inc_bool = None
            ## if its a no error line, removing the 1st or last will never break it
            ## we just need one success
            while pt_2 < len(new_line):
                gap = abs(new_line[pt_2] - new_line[pt_1])
                if inc_bool == None: # runs on first iteration
                    inc_bool = new_line[pt_2] > new_line[pt_1] # true if inc, false if not -- if 0, gap condish will pick it up
                else:
                    if (new_line[pt_2] > new_line[pt_1]) != inc_bool: ## if it flips it's unsucc ## if its 0 next check will find
                        break
                
                if gap < 1 or gap > 3:
                    break

                pt_1 += 1
                pt_2 += 1
            # print(f"full: {line_list}, abbrev: {new_line}, pt_2: {pt_2}")
            if pt_2 == len(new_line): ## if we ended successfully, it was successful
                num_success += 1
                # print(f"full: {line_list}, abbrev: {new_line}, pt_2: {pt_2}, SUCCESS")
                succ = True
                break ## if we made it through we know either gapping 1 or 0 nums will be successful

        
    print(num_success)




    #not 584

            


        




    # print(num_success)
     

             









            ## PT1
        #     if inc_bool == None:
        #         inc_bool = (line_list[pt_2] - line_list[pt_1]) > 0
        #     else:
        #         if ((line_list[pt_2] - line_list[pt_1]) > 0) != inc_bool: ## if it flips it's unsucc ## if its 0 next check will find
        #             break
            
        #     if abs(line_list[pt_2] - line_list[pt_1]) < 1 or abs(line_list[pt_2] - line_list[pt_1]) > 3:
        #         break

        #     pt_1 += 1
        #     pt_2 += 1

        # if pt_2 == len(line_list): ## if we ended successfully, it was successful
        #     num_success += 1
            