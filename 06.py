# AoC 2024
import time
import copy
import re

DAY = "6"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"


map = []
pointers = ["^", ">", "v", "<"]
boundary = "Q"

startRow = -1
startCol = -1
startDir = "."

#Part 2
def recursiveCheck( mapUpdate, row, column, direction, locations ):

    global startRow
    global startCol
    global startDir

    mapUpdate[row][column] = "O"
    row = startRow 
    column = startCol



    while (True):
        if(direction == "^"):
            nextR = row - 1
            nextC = column
            nextDir = ">"
        elif(direction == ">"):
            nextR = row
            nextC = column + 1
            nextDir = "v"
        elif(direction == "v"):
            nextR = row + 1
            nextC = column
            nextDir = "<"
        elif(direction == "<"):
            nextR = row
            nextC = column - 1
            nextDir = "^"

        if(mapUpdate[nextR][nextC] == boundary):
            #print(nextR, nextC)
            #print("Leaving the Map")    #exited map, no loop
            break
        elif((mapUpdate[nextR][nextC] == "#") or (mapUpdate[nextR][nextC] == "O") ): 
            direction = nextDir
            #print("turning Right to ", nextDir)
        elif((mapUpdate[nextR][nextC] == ".") or (map[nextR][nextC] in pointers)): 
            #print("moving to (", nextR, ", ", nextC, ") ",)
            row = nextR
            column = nextC
            
            #found a loop
            if( (row, column, direction) in locations):
                #print("Found loop:", mapUpdate)
                #print("Found loop:") #, locations)
                return 1

            #else, add it in & keep looking
            locations.add( (row, column, direction) )

    #exited loop, so must have exited map
    return 0



def main():

    global startRow
    global startCol
    global startDir

    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')

    row = -1
    column = -1
    direction = "."
    locations = set()


    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            templine = boundary + line + boundary     #add to prevent going outside array
            map.append(list(templine))
            for i in range(len(templine)):
                if (templine[i] in pointers):
                    column = i
                    row = len(map)
                    direction = templine[i]
                    print(row, ", ", column)
                    locations.add( (row, column) )

                    startRow = row
                    startCol = column
                    startDir = direction

                    #print(startRow, startCol)

    file.close()

    tempStr = []
    for x in range(len(map[0])): tempStr.append(boundary)
    
    map.insert(0, tempStr)   #add to prevent going outside array
    map.append(tempStr)      #add to prevent going outside array


    #Part 1
    while (True):
        if(direction == "^"):
            nextR = row - 1
            nextC = column
            nextDir = ">"
        elif(direction == ">"):
            nextR = row
            nextC = column + 1
            nextDir = "v"
        elif(direction == "v"):
            nextR = row + 1
            nextC = column
            nextDir = "<"
        elif(direction == "<"):
            nextR = row
            nextC = column - 1
            nextDir = "^"

        if(map[nextR][nextC] == boundary):
            #print("Leaving the Map")
            break
        elif(map[nextR][nextC] == "#"): 
            direction = nextDir
            #print("turning Right to ", nextDir)
        elif((map[nextR][nextC] == ".") or (map[nextR][nextC] in pointers)): 
            #print("moving to (", nextR, ", ", nextC, ") ", locations)
            row = nextR
            column = nextC
            locations.add( (row, column) )


    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", len(locations) )


    #Part 2
    initialLoc = (startRow, startCol, startDir)
    initialSet = set()
    initialSet.add( initialLoc )
    result_part2 = 0

    start = time.time()
    for j in range(len(map)):
        for k in range(len(map[0])):
            if map[j][k] == ".": 
                result_part2 += recursiveCheck( copy.deepcopy(map), j, k, startDir, initialSet.copy() )

    print("Part 2:", result_part2)
    print("Part 2 time: ", time.time() - start)     #160.21273112297058 seconds


main()
