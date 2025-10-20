# AoC 2024
import time
import copy
import re

DAY = "10"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"


map = []
trailEnd = set()
boundary = "Q"


#Part 1
def recursive( row, column ):

    global trailEnd

    if map[row][column] == 9:
        trailEnd.add( (row, column) )
        return 1
    
    count = 0

    if(map[row-1][column] == (map[row][column] + 1)):
        #print(map[row][column], map[row-1][column] ) 
        count += recursive( row-1, column )
    if(map[row+1][column] == (map[row][column] + 1)): 
        #print(map[row][column], map[row+1][column] ) 
        count += recursive( row+1, column )

    if(map[row][column-1] == (map[row][column] + 1)): 
        #print(map[row][column], map[row][column-1] ) 
        count += recursive( row, column-1 )
    if(map[row][column+1] == (map[row][column] + 1)): 
        #print(map[row][column], map[row][column+1] ) 
        count += recursive( row, column+1 )


    return count



def main():


    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')
    global trailEnd

    locations = set()
    start = time.time()
    count = 1

    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            templine = list(boundary + line + boundary)    #add to prevent going outside array
            for i in range(len(templine)):
                if (templine[i] != boundary) and (templine[i] != "."):
                    templine[i] = int(templine[i])
                if templine[i] == 0:
                    locations.add( (count, i) )
            count += 1 
            map.append(list(templine))


    file.close()

    tempStr = []
    for x in range(len(map[0])): tempStr.append(boundary)
    
    map.insert(0, tempStr)   #add to prevent going outside array
    map.append(tempStr)      #add to prevent going outside array


    result_part1 = 0        #part 1
    recursive_result = 0    #part 2

    
    for coord in locations:
        trailEnd.clear()
        recursive_result += recursive(coord[0], coord[1])
        result_part1 += len(trailEnd)


    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", result_part1 )


    print("Part 2:", recursive_result)
    print("Part 2 time: ", time.time() - start)     #0.047632694244384766 seconds


main()
