## up down left right (diag-right, diag-left)* 2 (up or down) == 8 possible matches

# XASXMAXXMS
# XASAMSSMAM
# MXSXMAAMXA
# SAMMMSSMMX
# MASAAAAMSM
# SSMXMSMAAM
# XXXXMAMMMS
# MMXSSXSMXA
# AXMXMASMMA
# XMAMSXSASA
# ../Inputs/detectPattern04Input.txt
with open("../Inputs/detectPattern04Input.txt", "r") as file:
    two_d = []
    for line in file:
        two_d.append(line.strip()) ## construct our graph
    matches = 0
    ## PART 2 -- FIND 2 MAS in X pattern (A in middle)
    # up left, down right have to form a MAS
    # same with down left, up right
    for y in range(len(two_d)):
        horz_l = two_d[y]
        for x in range(len(horz_l)):
            letter = horz_l[x]
            if not letter == "A":
                continue
            up_down = {"M", "S"} ## upper left to down right
            down_up = {"M", "S"} ## down left to upper right


            if (x > 0 and (x < len(horz_l) - 1)) and (y > 0 and (y < len(two_d) - 1)):
                up_left = two_d[y-1][x-1]
                down_right = two_d[y+1][x+1]

                down_left = two_d[y+1][x-1]
                up_right = two_d[y-1][x+1]

                # print(f"a-pos: y= {y}, x= {x}", "up_down", up_left, down_right, "down_up", down_left, up_right )
                #2,5 2,6 3,1 4,1 6,5 should prob be matches

                if up_left in up_down:
                    up_down.remove(up_left)
                else:
                    # print("breaking up_left", up_left)
                    # we found invalid char or char is already counted
                    continue

                if down_right in up_down:
                    up_down.remove(down_right)
                else:
                    # print("breaking down_right", down_right)
                    continue

                if down_left in down_up:
                    down_up.remove(down_left)
                else:
                    # print("breaking down_left", down_left)
                    continue

                if up_right in down_up:
                    down_up.remove(up_right)
                else:
                    # print("breaking up_right", up_right)
                    continue

                # print("found one", f"a-pos: y= {y}, x= {x}", "up_down", up_left, down_right, "down_up", down_left, up_right)
                matches += 1




print(matches)





































    ## PART 1
    # for y in range(len(two_d)):
    #     horz_l = two_d[y]
    #     for x in range(len(horz_l)):
    #         letter = horz_l[x]
    #         # print(letter)
    #         if not letter == "X":
    #             continue ## we don't care if it's not an X

    #         matches_obj = {"diag_l":None, "diag_r":None, "diag_up":None, "diag_down":None, "left":None, "right":None,"up":None, "down":None}

    #         right = "".join([_ for _ in horz_l[x:x+4]])
    #         if right == "XMAS":
    #             matches += 1
    #             # print("right_match", y, x)

            
    #         left = "".join([_ for _ in reversed(horz_l[x-3:x+1])])
    #         if left == "XMAS":
    #             matches += 1
    #             # print("left_match", y, x)
            
    #         down = "".join([two_d[vert][x] for vert in range(y, y+4) if len(two_d[y:]) > 3])
    #         if down == "XMAS":
    #             matches += 1
    #             # print("down_match", y, x)
            
    #         up = "".join([two_d[vert][x] for vert in range(y, y-4,-1) if len(two_d[:y+1]) > 3])
    #         if up == "XMAS":
    #             matches += 1
    #             # print("up_match", y, x)
            
    #         #       down     |  up (diags)
    #         #Right  x+1, y+1 | x+1, y-1
    #         #Left   x-1, y+1 | x-1, y-1 
    #         right_down_diag = ""
    #         a = y
    #         b = x
    #         while len(right_down_diag) < 4 and ((len(two_d) - y > 3) and (len(horz_l) -  x > 3)): # gap between index and end must be > 3, len not being 0 index offset by fact that we have to not include x (i.e. length to end including x has to be > 3)
    #             right_down_diag += two_d[a][b]
    #             a += 1
    #             b += 1 
    #         if right_down_diag == "XMAS":
    #             matches += 1


    #         left_down_diag = ""
    #         n = y
    #         m = x
    #         while len(left_down_diag) < 4 and ((len(two_d) - y > 3) and (x > 2)): # have to be atleast 3rd index
    #             left_down_diag += two_d[n][m]
    #             n += 1
    #             m -= 1 
    #         if left_down_diag == "XMAS":
    #             matches += 1

    #         right_up_diag = ""
    #         r = y
    #         t = x
    #         while len(right_up_diag) < 4 and ((y > 2) and len(horz_l) -  x > 3): # have to be atleast 3rd index
    #             right_up_diag += two_d[r][t]
    #             r -= 1
    #             t += 1
    #         if right_up_diag == "XMAS":
    #             matches += 1

    #         left_up_diag = ""
    #         q = y
    #         w = x
    #         while len(left_up_diag) < 4 and ((y > 2) and (x > 2)): # have to be atleast 3rd index
    #             left_up_diag += two_d[q][w]
    #             q -= 1
    #             w -= 1
    #         if left_up_diag == "XMAS":
    #             matches += 1

# print(matches)                
            
