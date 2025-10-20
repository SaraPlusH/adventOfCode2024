# AoC 2024
import time
import copy
import re

DAY = "8"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"


map = []
antiLoc_Part2 = set()

def addAntinode(row, col, rDelta, cDelta, upFlag):

    while(True):
        if(upFlag):

            tempRow = (row + rDelta)
            tempCol = (col + cDelta)
            if( (0 <= tempRow < len(map)) and (0 <= tempCol < len(map[0])) ):
                antinodeUp = ( tempRow, tempCol )
                antiLoc_Part2.add(antinodeUp)
                row = tempRow
                col = tempCol
            else: return

        else:
            tempRow = (row - rDelta)
            tempCol = (col - cDelta)
            if( (0 <= tempRow < len(map)) and (0 <= tempCol < len(map[0])) ):
                antinodeDn = ( tempRow, tempCol )
                antiLoc_Part2.add(antinodeDn)
                row = tempRow
                col = tempCol
            else: return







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
            map.append(list(line))

    file.close()
    start = time.time()

    #Part 1
    antenna = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O",
               "P","Q","R","S","T","U","V","W","X","Y","Z","a","b","c","d",
               "e","f","g","h","i","j","k","l","m","n","o","p","q","r","s",
               "t","u","v","w","x","y","z","0","1","2","3","4","5","6","7",
               "8","9"]

    antiLoc_Part1 = set()
    global antiLoc_Part2

    for an in antenna:

        anLoc = []
        
        for r in range(len(map)):
            for c in range(len(map[r])):
                if(map[r][c] == an):
                    anLoc.append( [r, c] ) #find all other instances of that antenna
        

        if(len(anLoc) >= 2):    #more than 2 antenna

            #for each pair: calc distance between antenna
            for i in range(len(anLoc)):
                for j in range(i+1, len(anLoc)):

                    #For part 2, need to add in node that will generate antinode
                    tupTop = (anLoc[i][0], anLoc[i][1])
                    tupDow = (anLoc[j][0], anLoc[j][1])
                    antiLoc_Part2.add(tupTop)
                    antiLoc_Part2.add(tupDow)

                    #calc distance to antinodes & add to locations if inside boundaries
                    rDelta = anLoc[i][0] - anLoc[j][0]
                    cDelta = anLoc[i][1] - anLoc[j][1]
                    tempRow = (anLoc[i][0] + rDelta)
                    tempCol = (anLoc[i][1] + cDelta)

                    if( (0 <= tempRow < len(map)) and (0 <= tempCol < len(map[0])) ):
                        antinodeUp = ( tempRow, tempCol )
                        antiLoc_Part1.add(antinodeUp)
                        antiLoc_Part2.add(antinodeUp)
                        addAntinode(tempRow, tempCol, rDelta, cDelta, True)

                    tempRow = (anLoc[j][0] - rDelta)
                    tempCol = (anLoc[j][1] - cDelta)

                    if( (0 <= tempRow < len(map)) and (0 <= tempCol < len(map[0])) ):
                        antinodeDn = ( tempRow, tempCol )
                        antiLoc_Part1.add(antinodeDn)
                        antiLoc_Part2.add(antinodeDn)
                        addAntinode(tempRow, tempCol, rDelta, cDelta, False)


    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", len(antiLoc_Part1) )

    #Part 2
    print("Part 2:", len(antiLoc_Part2) )       #1162 is too low
    print("Runtime: ", time.time() - start)                     #0.026045560836791992 sec


main()
