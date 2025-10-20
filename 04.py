# AoC 2024
import copy
import re

DAY = "4"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"


puzzle = []


#r = row    c = column  (position to be checking)
#direct = direction to move in for future
#char = what character to be looking for
def recursion( r, c, direct, char):

    if(char == "S"):    # reached the end of the puzzel
        if (puzzle[r][c] == char): return 1     #success 
        else: return 0                          #FAILED
    
    #M or A success
    if(puzzle[r][c] == char):

        #assume char == M
        newChar = "A"
        if(char == "A"): newChar = "S"

        
        if( direct == "L"): return recursion(r, c-1, direct, newChar)
        elif( direct == "R"): return recursion(r, c+1, direct, newChar)
        elif( direct == "U"): return recursion(r-1, c, direct, newChar)
        elif( direct == "D"): return recursion(r+1, c, direct, newChar)
        elif( direct == "V"): return recursion(r-1, c+1, direct, newChar)
        elif( direct == "W"): return recursion(r-1, c-1, direct, newChar)
        elif( direct == "Y"): return recursion(r+1, c+1, direct, newChar)
        elif( direct == "Z"): return recursion(r+1, c-1, direct, newChar)
        else: print( r, "  ", c, "  ", direct, "  ", char , "  ", newChar )

    else: return 0  #M or A fail

    return 100000000000000000   #incl jic something falls through











def main():
    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')



    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            templine = "Q" + line + "Q"     #add to prevent going outside array
            puzzle.append(templine)


    file.close()

    tempStr = ""
    for x in range(len(puzzle[0])): tempStr += "Q"
    
    puzzle.insert(0, tempStr)   #add to prevent going outside array
    puzzle.append(tempStr)      #add to prevent going outside array
    

    result = 0
    for r in range(len(puzzle)):
        for c in range(len(puzzle[r])):
            if(puzzle[r][c] == "X"): #starting point, start checking around

                # left
                result += recursion(r, c-1, "L", "M")

                # right
                result += recursion(r, c+1, "R", "M")

                # up
                result += recursion(r-1, c, "U", "M")

                # down
                result += recursion(r+1, c, "D", "M")

                # Diagonal up & right
                result += recursion(r-1, c+1, "V", "M")

                # Diagonal up & left
                result += recursion(r-1, c-1, "W", "M")

                # Diagonal down & right
                result += recursion(r+1, c+1, "Y", "M")

                # Diagonal down & left
                result += recursion(r+1, c-1, "Z", "M")




    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", result)
    
    result_part2 = 0
    for r1 in range(len(puzzle)):
        for c1 in range(len(puzzle[r1])):
            if(puzzle[r1][c1] == "A"): #starting point, start checking around

                if( (puzzle[r1-1][c1-1] == "M") and (puzzle[r1+1][c1-1] == "M") and 
                    (puzzle[r1-1][c1+1] == "S") and (puzzle[r1+1][c1+1] == "S")):
                    result_part2 += 1

                elif( (puzzle[r1-1][c1-1] == "S") and (puzzle[r1+1][c1-1] == "M") and 
                    (puzzle[r1-1][c1+1] == "S") and (puzzle[r1+1][c1+1] == "M")):
                    result_part2 += 1

                elif( (puzzle[r1-1][c1-1] == "M") and (puzzle[r1+1][c1-1] == "S") and 
                    (puzzle[r1-1][c1+1] == "M") and (puzzle[r1+1][c1+1] == "S")):
                    result_part2 += 1

                elif( (puzzle[r1-1][c1-1] == "S") and (puzzle[r1+1][c1-1] == "S") and 
                    (puzzle[r1-1][c1+1] == "M") and (puzzle[r1+1][c1+1] == "M")):
                    result_part2 += 1

    print("Part 2:", result_part2)


main()
