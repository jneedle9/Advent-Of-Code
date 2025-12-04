#584,160 Appears to be the test sum
# don't\(\)
# /(?<=do\(\)).*(mul\(\d+,\d+\)).*(?=don't\(\))|(?<=do\(\)).*(mul\(\d+,\d+\)).*/gm <-- so far
# mul\((\d+,\d+)\)
# (?:(?<=do\(\)).*?(mul\(\d+,\d+\)).*?(?=don't\(\))) <-- .*? = lazy version of .* (match any 0 or more times)
#mul(x,y) min size of sequence == 8
# (?:(?<=do\(\)).*?(mul\(\d+,\d+\)).*?(?=don't\(\)))|(?:(?<=do\(\))).*?(mul\(\d+,\d+\))|(?<!=don't\(\))(mul\(\d+,\d+\))
#(?:(?<=don't\(\))[\S\s]*?(?:(?=do\(\))|$))|mul\((\d+,\d+)\) <-- latest - check out do()don't()sdasmul(1,5) sort of pattern, also don't:don't
import re
# ../Inputs/detectPattern03Input.txt
with open("../Inputs/detectPattern03Input.txt") as file:
    total_sum = 0
    # num_or_sym = {0,1,2,3,4,5,6,7,8,9,","}
    # r'(?:(don\'t())[\S\s]*?(?=do()))|(mul(\d+,\d+))')
    command_bool = True
    for line in file:
        patterns = re.finditer(r"mul\((\d+,\d+)\)|don't\(\)|do\(\)", line.strip()) ## answer too high?
        # patterns =  [[int(x) for x in pat.split(",") ] for pat in patterns if pat]
        
        for pat in patterns:
            commd = pat.group()
            if commd == "don't()":
                command_bool = False
            elif commd == "do()":
                command_bool = True
            elif pat[1] and command_bool:
                nums = [int(x) for x in pat[1].split(",")]
                total_sum += nums[0] * nums[1]
                
    print(total_sum)

        # for pair_list in patterns:
        #     total_sum += (pair_list[0] * pair_list[1])
        
        




        ##part 1
        # patterns = (re.findall(r'mul\((\d+,\d+)\)', line)) # select group following mul with '(' digit(s) comma digits ')' pattern
        # patterns = [[int(x) for x in pat.split(",")] for pat in patterns] # split by commas, convert to int
        # for pair_list in patterns:
        #     total_sum += (pair_list[0] * pair_list[1])
    
        # part 2 same as one but we only take in ones with pos lookbehind showing "do()" stuff can be infront of the do but never behind
        # need to explicitly ignore don't because we could have a do then a don't following

    print(total_sum)












        ## non regex attempt lol
        # i = 0
        # while i < len(line)-7: ## make sure to iterate
        #     if line[i:i+4] == "mul(":
        #         ##i+3 == "("
        #         i += 3
        #         start = i
        #         end_i = i + 1
        #         while end_i < len(line) and line[end_i] != "m": ## make sure to adjust end_i to i
        #             end = line[end_i]
        #             if end == ")": ##!! can't do this, what if its an immediate close )
        #                 nums = line[start:end_i].split(",")
        #                 if len(nums) == 2: # if greater or less then we don't have 2 nums to multiply
        #                     total_sum += (nums[0] * nums[1])
        #                     i = end_i
        #                     break
        #             elif not end in num_or_sym: ## if we see letter or another ( for example
        #                 i = end_i
        #                 break
        #             else:
        #                 end_i += 1
        #         i = end_i
    # print(total_sum)




            

