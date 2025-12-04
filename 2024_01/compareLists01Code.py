
from collections import Counter
with open('../Inputs/compareLists01Input.txt', "r") as file:
    x, y = [], []
    for line in file:
        # print(line)
        
        line_pair = [int(x) for x in line.strip().split()]
        x.append(line_pair[0])
        y.append(line_pair[1])

    # x.sort() #Part 1
    # y.sort()
    # distance = 0
    # for i in range(len(x)):
    #     distance += abs(x[i] - y[i])
    # print(distance)
    score = 0
    freq_map_y = Counter(y)
    remove_dup = set(x)

    for num in remove_dup:
        if num in freq_map_y:
            score += (num * freq_map_y[num])
        ## if it doesn't appear in right list, no need to add (num * 0), no similarity
    print(score)