# AoC 2024
import time
import copy
import re

DAY = "13"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"


map = []
boundary = "#"



def main():

    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')
    start = time.time()
    result_part1 = 0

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
            PrizeX = int(line[0]) 
            PrizeY = int(line[1])

            line = file.readline()  #Skip blank inbetween

            print(lineAX, lineAY, lineBX, lineBY, PrizeX, PrizeY)

            #PART 1
            minn = 500  #can't possibly be this
            for A in range(101):
                for B in range(101):
                    testX = lineAX*A + B*lineBX
                    testY = lineAY*A + B*lineBY
                
                    if( (testX == PrizeX) and (testY == PrizeY) ):
                        print("Hit ==: ")
                        if (minn > (3*A + B)): 
                            minn = (3*A + B)
                    elif((testX > PrizeX) or (testY > PrizeY)):
                        break   #overshot
            
            if(minn < 500):
                print("new Minn: ", minn)
                result_part1 += minn
                    

    file.close()

   
   


    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", result_part1 )             #0.7254750728607178
    print("Part 1 time: ", time.time() - start)     #160.21273112297058 seconds


main()
