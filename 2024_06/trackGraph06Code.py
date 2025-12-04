# "If there is something directly in front of you, turn right 90 degrees.
# Otherwise, take a step forward."
# Count the distinct positions before going off the edge (our endpoint)
# make 2-d graph of the positions with coordinates like [y][x]
# use True, False, or None for each spot to show if its been visited, or if its an obstacle (none)
# if it was false and flips to True, tally that



# ../Inputs/trackGraph06Input.txt
with open("../Inputs/trackGraph06Input.txt", "r") as file:
    xy_graph = []
    starting_pos = [0,0]
    for line in file:
        repre_line = []
        for symb_i in range(len(line.strip())):
            if line[symb_i] == ".":
                repre_line.append(False)
            elif line[symb_i] == "^":
                repre_line.append(True)
                starting_pos = [len(xy_graph), symb_i] # len works because it's before we append so it becomes 0 indexed
            else:
                repre_line.append(None)
        xy_graph.append(repre_line)
    print(f"bare xy_graph, depth: {len(xy_graph)}, width {len(xy_graph[0])}")
    ## Part Two notes:
    # need to find all spots that create a loop
    # The guard is guaranteed to loop if the spot has been visited and was triggered in the same direction
    # Therefore, knowing the direction of the trigger might be important
    # Need to probe the nodes that are 90 degrees from that node, if it's been visited in the direction of a 90 degree turn then we know to block
    # We need a way to re-run the simulation - which means we need escape condition
    # escape condition = seeing node that's been visited in same direction
    # what terminates the outer loop?







































    ## need a system for rotating the pointer.
    ## default == up which means y -1 and x 0
    ## moving right makes        y 0 and x +1
    ## going down makes          y +1 and x 0
    ## going left makes          y 0 and x -1
    ## transformation = if it's y, transfer to x and flip sign, if it's x transfer to y and keep sign


    # 
    ## if y (either 1 or -1): x, y = y, x ## switch them
    #     if x < 0: x *= -1 # if the new x, previous y was -1, reverse sign
    #  elif x (either 1 or -1): x, y = y, x
    #   # don't flip the sign if it's x 
    #####################################################################PART 1####################################################
    # y, y_step = starting_pos[0], -1
    # x, x_step = starting_pos[1], 0
    # steps_visited = 1 # for starting point 
    # repeats = 0
    # while True:
    #     # check if spot ahead in current config is None (an obstacle). If it is we use below to switch signs before move
    #     # moving off the graph will stop the loop anyways
    #     # print(f"new iter y={y}, x={x}, point={xy_graph[y][x]}")

    #     nxt_y = y + y_step
    #     nxt_x = x + x_step
    #     if nxt_y == len(xy_graph) or nxt_y < 0 or nxt_x < 0 or nxt_x == len(xy_graph[0]): ## need this to ensure the next stuff exists to check
    #         print("breaking")
    #         break
    #     elif xy_graph[nxt_y][nxt_x] != None: # if its not an obstacle
    #         if xy_graph[nxt_y][nxt_x] == False:
    #             xy_graph[nxt_y][nxt_x] = True
    #             steps_visited += 1
    #             # print(f"new flip, steps visited = {steps_visited} yDir= {y_step}, xDir= {x_step}, coords: y={y}, x={x} " ) ##46y 40x
    #             ## stops after facing down 
    #         else:
    #             repeats += 1
    #             # print(f"repeat {repeats} yDir= {y_step}, xDir= {x_step}, coords: y={y}, x={x} ")

    #         x += x_step # continue same direction
    #         y += y_step
    #     else: ## meaning it's none i.e. a barrier
    #         if y_step: # either 1 or -1
    #             x_step, y_step = y_step, x_step # switch the movement to x_step
    #             x_step *= -1 # switch signs when its a y changing (up/down switch to right/left)
    #         elif x_step: # if it's x_step we just want to switch to y - left is switching to up (both neg), opposite for right->down
    #             x_step, y_step = y_step, x_step

    ##!! main problem is: are we in an infinite loop or is the algo just too slow for a graph with lots of repitions
    ## I think I know how to speed it up (with a dict where each node holds how many steps in a certain direction you can take)
    ## a little extra pre-processing
    # but first I need to think of a way to ensure we haven't accidentally entered an infinite loop 
    # conclusion: seeing as we repeat more than 1 million times without seeing a single new flip, I think we have a loop!
    # what happens if we see a barrier, turn and see another barrier
    # The problem: y and x are going off the left or the top meaning they get into negative numbers # 5096 is too high
