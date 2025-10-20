# AoC 2024
import time
import copy
import re

DAY = "14"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"


def main():

    xEdge = 0
    yEdge = 0

    #read in file
    if(TEST_DATA): 
        fileName = FILE_BASE + DAY + "_test" + FILE_END
        xEdge = 11
        yEdge = 7
    else: 
        fileName = FILE_BASE + DAY + FILE_END
        xEdge = 101
        yEdge = 103

    file = open(fileName, 'r')
    start = time.time()
    result_part1 = 0
    robots = []

    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            line = line.strip("p=")
            temp = line.split(",")

            px = int(temp[0])

            mid = temp[1].split(" v=")
            py = int(mid[0])

            vx = int(mid[1])
            vy = int(temp[2])
            robots.append([px, py, vx, vy])

    file.close()

    #PART 1
    for r in robots:
        newPX = r[0] + (r[2] * 100)
        newPY = r[1] + (r[3] * 100)
        r[0] = newPX % xEdge
        r[1] = newPY % yEdge
        
    quad1 = 0
    quad2 = 0
    quad3 = 0
    quad4 = 0

    for j in robots: 
        if(j[0] < (xEdge/2 -1) and  j[1] < (yEdge/2 -1) ): quad1 += 1
        elif(j[0] > (xEdge/2) and  j[1] < (yEdge/2 - 1) ): quad3 += 1
        elif(j[0] < (xEdge/2 - 1) and  j[1] > (yEdge/2) ): quad2 += 1
        elif(j[0] > (xEdge/2) and  j[1] > (yEdge/2) ): quad4 += 1


    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", (quad1 * quad2 * quad3 * quad4) )             #0.005072593688964844




    #PART 2
    map = []
    templine = []
    for e in range(yEdge): templine.append(" ")

    fileName = "0.txt"
    for k in range(10000):

        tempMap = []
        spots = set()
        for d in range(xEdge):  tempMap.append(copy.deepcopy(templine))

        for rr in robots:
            newPX = rr[0] + rr[2]
            newPY = rr[1] + rr[3]
            rr[0] = newPX % xEdge
            rr[1] = newPY % yEdge

            tempMap[rr[0]][rr[1]] = "#"
            tempTup = (rr[0], rr[1])
            spots.add(tempTup)
        

        if ((k % 250) == 0): fileName = str(k) + ".txt"


        #Someone on reddit posited that to get a Christmas Tree, you need to have ALL robots visible
        #Add print to indicate where that's true & check those maps visually
        if((len(robots)) == len(spots)): 
            print("Part 2: Visually Check Map ", k, " [Answer to submit would be", k + 101, "]")

        with open(fileName, "a") as f:
            print(k, file=f)
            for ff in range(len(tempMap)): print(tempMap[ff], file=f)
            print("\n\n", file=f)

        tempMap.clear()

    # Prints to check 1470 & 7671; 7671 IS the tree (thanks person on Reddit)
    # Add 101 to k because first map is #0 & doing 100 position moves already in Part 1
    print("Part 2 time: ", time.time() - start) 
    #Time = 95.11484909057617 sec because having it print ALL maps in case reddit person was wrong


main()
