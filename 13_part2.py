# AoC 2024
import time
import copy
import re

DAY = "13"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"

def main():

    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')
    start = time.time()
    result = 0

    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            line = line.strip("Button A: X+")
            line = line.split(", Y+")
            lineAX = int(line[0])
            lineAY = int(line[1])

            line = file.readline()
            line = line.strip()
            line = line.strip("Button B: X+")
            line = line.split(", Y+")
            lineBX = int(line[0]) 
            lineBY = int(line[1])

            line = file.readline()
            line = line.strip()
            line = line.strip("Prize: X=")
            line = line.split(", Y=")
            PrizeX = int(line[0]) + 10000000000000
            PrizeY = int(line[1]) + 10000000000000

            line = file.readline()  #Skip blank inbetween

            bDiv = (lineBX / lineBY)
            aSol = ((PrizeX - (bDiv * PrizeY)) / (lineAX - (bDiv * lineAY)))
            bSol = ((PrizeX - (lineAX * aSol)) / lineBX)

            if (((aSol % 1) < .001) or ((aSol % 1) > .999)):
                if (((bSol % 1) < .001) or ((bSol % 1) > .999)): 
                    result += (3*round(aSol) + round(bSol))
                    #print("Success: ", aSol, ",", bSol, "  -- [", (aSol % 1), "  -  ", (bSol % 1))
                    
                #else: print("2nd FAIL: ", aSol, ",", bSol , "  -- [", (aSol % 1), "  -  ", (bSol % 1))   
            #else: print("1st FAIL: ", aSol, ",", bSol, "  -- [", (aSol % 1), "  -  ", (bSol % 1))
    
    file.close()

   

    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 2:", result )                       #101 214 869 433 312 IS CORRECT
    print("Part 2 time: ", time.time() - start)     #0.002393484115600586


main()
