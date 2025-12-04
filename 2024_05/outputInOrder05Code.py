#If both X and Y in updates, X must become before Y in the instance of X|Y
# Figure out if update is correctly ordered. If it is, take the middle number and add it to the tally (floor divide?)
# The rules only apply to each individual update. We don't need to know the rules for nums not in the update
# Dictionary will be useful here.
# we have a: b,c,d - should we check if point 2 is behind  b c or d if we can't immediately find it in {b,c,d}


# "Because the update does not include some page numbers, the ordering rules involving those missing page numbers are ignored."
# So unless I'm mistaken pt_1 being > pt_2 by proxy of some other number having the rule of being < pt_1 and > pt_2 *does not matter*

# count smaller than pivot - 1 = partition index 
# we could simply use the left count, but when they crossover it won't be accurate
# if they crossed over it means the element left has stopped on is already sorted
# ../Inputs/outputInOrder05Input.txt
with open("../Inputs/outputInOrder05Input.txt", "r") as file:
#!! use the median as pivot
# make sure pivot removed in later recursion
# should we just re-attempt the whole thing
    rules_dict = {}
    updates = []
    for line in file:
        if "|" in line:
            x = line.strip().split("|")
            if not x[0] in rules_dict:
                rules_dict[x[0]] = {"before": set(), "after": set([x[1]])}
            else:
                rules_dict[x[0]]["after"].add(x[1])
            
            if not x[1] in rules_dict:
                rules_dict[x[1]] = {"before": set([x[0]]), "after": set()}
            else:
                rules_dict[x[1]]["before"].add(x[0])

        elif "," in line:
            updates.append(line.strip().split(","))
    

    # could use a two pointer
    # say there's 5 entries.
    # If something is in x and y's set, and x is in someone else's set (not y)
    # then that something is not the median despite only have two things before it.
    # but if we could prove that thing has 2 has two other elements in its set then its the median because before==after
    # 
    # there's another edgecase though. There's a world in which an element with no entry is median
    # if the element appears in x and y's set but has no set of it's own and element i = 3 and 4 come after y then that element is the median
    # but is such an ambiguously defined median allowed? because that element could come after 3 and still be following the rules

    # what if the median is found after y only. our proposed algo would see that the ele is in y's set but not x's
    # if ele comes after y and y after x, we can infer that ele comes after two elements
    # what if we save the results from earlier iterations
    # we could also change the algo for rules dict so it shows a before and after
    #"element comes before abc (what we have) and after xyz" # every entry should be represented that way.
    
    # lets first attempt one where we just count and hope that rules dict faithfully gathers every element before and after it 


    def findMedian(update, rules_dict):
        ## Find the element that has an equal num before and after ## assuming there's an odd num, assuming rules explicitly state what's before and behind
        for x in range(len(update)):
            element = update[x]
            if len(update) == 1: ## this is the median
                return element
            before = 0
            after = 0
            for i in range(len(update)): 
                if i == x: # don't count the same element
                    continue
                if update[i] in rules_dict[element]["before"]:
                    before += 1
                elif update[i] in rules_dict[element]["after"] or update[i] == element: # if its duplicate we can just chalk it up to after
                    after += 1
            if after == before:
                return element

    median_sum = 0
    for x in updates:
        corrected_median = None
        pt_1 = 0
        pt_2 = 1
        while pt_2 < len(x):
            if x[pt_1] in rules_dict and x[pt_2] in rules_dict[x[pt_1]]["after"]: ## if there's no rule (x|y) we break
                # print(f"Found match, {x[pt_2]}, {rules_dict[x[pt_1]]}")
                pt_1 += 1
                pt_2 += 1
            else: # we have incorrect string, time to run part
                corrected_median = findMedian(x, rules_dict)
                break


        if corrected_median: # if we defined it, its broken
            median_sum += int(corrected_median)
    print(median_sum)
    ## correct answer 4077!
                

###################################################BEGIN OF PARTITION SUBALGO ATTEMPT #############################################
    # def partition(begin, end, full_l, rules_dict): # start at -1 and len(), it will adjust 1 automatically
    #     # give it the full list and define the beginning and end points so we don't have to create new substrings (slower)
    #     # need to make swaps but not return anything
    #     # **smaller means pivot exists as a part of the set for another element. bigger means element exists in pivot's set**
    #     # print(f"operating on {full_l[begin+1:end]}, current full l = {full_l}, pivot = {full_l[begin + (end-begin)//2]}")
    #     if (end) - (begin+1) <= 1: # can't swap 1 element ## sloppy!!!!!!!!!!!!
    #         # print(f"returning")
    #         return
    #     left = begin
    #     right = end

    #     pivot = full_l[(begin+(end-begin)//2)] ## select pivot as median - when there's even amount of elements, round down
    #     # partition_i = begin + 1
    #     while True:
    #             while right > -1: ## if the entry isn't there we skip
    #                 right -= 1
    #                 # print(f"right, looking at {full_l[right]}, i={right}")
    #                 if full_l[right] == pivot or (full_l[right] in rules_dict and pivot in rules_dict[full_l[right]]): # meaning pivot should be coming after right side element
    #                     # print(f"stopping at {full_l[right]}, i={right}")
    #                     break
                
    #             while left < len(full_l):
    #                 left += 1
    #                 # partition_i += 1
    #                 # print(f"left, looking at {full_l[left]}, i={left}")
    #                 if full_l[left] == pivot or (pivot in rules_dict and full_l[left] in rules_dict[pivot]): ## meaning left element should come after pivot
    #                     # partition_i -= 1 # if we stop it means we're looking at bigger element, so have to undo previous increment (above ^^) 
    #                     # print(f"decrementing i because we stopped, {partition_i}, element={full_l[left]}")
    #                     # print(f"stopping at {full_l[left]}, i={left}")
    #                     break # break on elements we want to stop
                
    #             ## the point where j cross is pivot?
    #             if left >= right: # stop swapping once they cross
    #                 # print(f"breaking point {left}, {right}, partition_i={partition_i}, element={full_l[partition_i]}")
    #                 partition_i = right  
    #                 # print(f"parting left begin={begin+1} end = {partition_i-1}")
    #                 partition(begin, partition_i, full_l, rules_dict) #partition left
    #                 # print(f"parting right begin={partition_i} end = {end}")
    #                 partition(partition_i, end, full_l, rules_dict) # partition right
    #                 ## begin and end will change with recursive depth - end will switch to partition for ex
    #                 break

    #             # print(f"swapping left: {full_l[left]}, right: {full_l[right]}, iterating partition_i {partition_i+1}")
    #             # partition_i += 1 # if we stop it means there's a smaller element on the right i.e. an element smaller than piv
    #             full_l[left], full_l[right] = full_l[right], full_l[left]
    ################################################# END of Partition sub algo #################################################
    # median_sum = 0
    # for x in updates:
    #     pt_1 = 0
    #     pt_2 = 1    
    #     while pt_2 < len(x):
    #         if x[pt_1] in rules_dict and x[pt_2] in rules_dict[x[pt_1]]: ## if there's no rule (x|y) we break
    #             # print(f"Found match, {x[pt_2]}, {rules_dict[x[pt_1]]}")
    #             pt_1 += 1
    #             pt_2 += 1
    #         else: # we have incorrect string, time to run part
    #             pass
    #             # partition(-1,len(x),x,rules_dict)

    #     median_sum += int(x[(len(x)//2)]) # if it wasn't sorted, will sort so we should choose correct median
    # print(median_sum)
    ## !! 9277, wrong answer, "too high"
    #  we could try to cheese it by iterating and finding the element that appears in an equal # of entries and has an equal # following it i.e. the median     

    ## !!we recursing infinitely -- left swap 1 and 2
    # part two example and notes
    ## [1,3] means already sorted, so we don't drill down to size where escape condition fires
    ## partition index is = count of elements smaller than pivot - 1 - everything to left is smaller, to the right is larger
    ## each partition needs to select this element so we can recurse on each side ([:part + 1], [part + 1:])

    # rules_dict = {1: {2,3,4,5,6,7,8,9,10}, 2: {3,4,5,6,7,8,9,10}, 3: {4,5,6,7,8,9,10}, 4: {5,6,7,8,9,10},
    #                5: {6,7,8,9,10}, 6: {7,8,9,10}, 7: {8,9,10}, 8: {9, 10}, 9: {10} } ## no 10 entry
    # update = [5, 3, 8, 4, 2, 7, 1, 10]
    ## partition seems to work for first iteration, need way to perpetuate it and then stop so whole list gets sorted
        






    # rules_dict = {}
    # updates = []
    # median_sum = 0
    # if we iterate, we can assume that the previously sorted ones are in order
    # as such, simply swapping wrong rules is bad because it will put the previously sorted behind many that come behind it
    # if we just move it to the front of the violated rule, doesn't that imply that the following previously sorted will still be good
    # edge case where there's no rule could make things funny. See a|b, b|c vs c,a,b -- rule for c/a doesn't exist
    # if we just brute force, that could be okay but its a bit inelegant.
    # we can try to do a quick sort (i.e choose pivot, partion around it and repeat on each side)
#     for line in file:
#         if "|" in line:
#             x = line.strip().split("|")
#             if x[0] in rules_dict:
#                 rules_dict[x[0]].add(x[1])
#             else:
#                 rules_dict[x[0]] = set([x[1]]) # have to convert from a list rather than a string because set(string) will break up nums
#         elif "," in line:
#             updates.append(line.strip().split(","))
#     testy = updates[2]

    # PART ONE
    # iterate through updates, checking rules_dict
    # for x in updates:
    #     pt_1 = 0
    #     pt_2 = 1    
    #     while pt_2 < len(x):
    #         if x[pt_1] in rules_dict and x[pt_2] in rules_dict[x[pt_1]]: ## if there's no rule (x|y) we break
    #             # print(f"Found match, {x[pt_2]}, {rules_dict[x[pt_1]]}")
    #             pt_1 += 1
    #             pt_2 += 1
    #         else:
    #             # print(f"Breaking, {x[pt_1]}, {x[pt_2]} {rules_dict[x[pt_1]] if pt_1 in rules_dict else "No Rule"} ")
    #             break
    #     if pt_2 == len(x):
    #         median_sum += int(x[(len(x)//2)])
    # print(median_sum)

    ## Part two is we have to look at the broken ones and properly order them
    ## if there's no entry it has to be at end I think (see 13 in example)
    
    

    


            